"""multi_agent_systems.py - three ways to make several agents cooperate.

Scenario: a telecom support desk. One customer message can touch the network,
billing AND fraud teams. Instead of one agent holding every tool and every
instruction, we split the work across specialists.

  1. SUPERVISOR (orchestrator)  - one boss agent calls specialists as TOOLS
                                  (ask_network / ask_billing / ask_fraud) and
                                  writes the final answer. Control stays central.
  2. HAND-OFF / SWARM           - a triage agent TRANSFERS the conversation to a
                                  specialist (transfer_to_billing ...). The active
                                  agent changes; a max_handoffs cap stops ping-pong.
  3. BLACKBOARD                 - agents never talk to each other; they read and
                                  write a shared state. A deterministic controller
                                  decides who runs next until a conclusion exists.

Run:  python LLM/21-multi-agent-systems/multi_agent_systems.py
      USE_CLAUDE=1 python LLM/21-multi-agent-systems/multi_agent_systems.py
The CrewAI rebuild of the same idea is in ./crewai (Agent / Task / Crew split).
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import (PHONE_RE, ZIP_RE, TOOL_IMPLS, AgentHooks, banner, describe,  # noqa: E402
                    get_llm, last_user_text, latest_tool_exchange, run_agent, tool_list)


# ---------------------------------------------------------------------------
# Specialists: each is a full agent (own system prompt + least-privilege tools)
# ---------------------------------------------------------------------------

@dataclass
class Specialist:
    name: str
    system: str
    tools: list[str]


SPECIALISTS = {
    "network": Specialist("network", "You are the NETWORK specialist. Diagnose outages with check_outage. "
                          "Answer in one sentence.", ["check_outage", "get_account"]),
    "billing": Specialist("billing", "You are the BILLING specialist. Explain bills with get_bill. "
                          "Outage credit policy: $2 per outage hour, max $15.", ["get_bill", "get_account"]),
    "fraud": Specialist("fraud", "You are the FRAUD specialist. Check SIM swaps with check_sim_swap and "
                        "rate takeover risk.", ["check_sim_swap", "get_account"]),
}


def specialist_policy(system, messages, tools):
    """Mock brain shared by all specialists: pick the one relevant tool, then summarise."""
    ex = latest_tool_exchange(messages)
    text = last_user_text(messages)
    phone = PHONE_RE.search(text)
    zip_m = ZIP_RE.search(PHONE_RE.sub("", text))
    if ex:
        facts = "; ".join(describe(e["name"], e["content"], e["is_error"]) for e in ex)
        if system.startswith("You are the BILLING") and "outage" in text.lower():
            hours = re.search(r"(\d+) hours", text)
            credit = min(2 * int(hours.group(1)), 15) if hours else 0
            facts += f". Recommended outage credit: ${credit}"
        return facts + "."
    if system.startswith("You are the NETWORK"):
        return [("check_outage", {"zip_code": zip_m.group()})] if zip_m else "Need a zip code."
    if system.startswith("You are the BILLING"):
        return [("get_bill", {"phone": phone.group()})] if phone else "Need a phone number."
    if system.startswith("You are the FRAUD"):
        return [("check_sim_swap", {"phone": phone.group()})] if phone else "Need a phone number."
    return "Not my area."


def run_specialist(llm, key: str, question: str) -> str:
    sp = SPECIALISTS[key]
    res = run_agent(llm, sp.system, [{"role": "user", "content": question}], tool_list(*sp.tools),
                    {t: TOOL_IMPLS[t] for t in sp.tools}, max_steps=4)
    print(f"      [{key} specialist] tools={[c['name'] for c in res.tool_calls]} -> {res.output}")
    return res.output


# ---------------------------------------------------------------------------
# 1. SUPERVISOR: specialists exposed as tools
# ---------------------------------------------------------------------------

def _ask_tool(key: str, what: str) -> dict:
    return {"name": f"ask_{key}", "description": f"Ask the {key} specialist about {what}. Include the "
            "phone number, zip code and all facts it needs: it cannot see this conversation.",
            "input_schema": {"type": "object", "required": ["question"],
                             "properties": {"question": {"type": "string"}}}}


SUPERVISOR_TOOLS = [_ask_tool("network", "outages and signal problems"),
                    _ask_tool("billing", "bills, charges and outage credits"),
                    _ask_tool("fraud", "SIM swaps and account takeover")]

SUPERVISOR_SYSTEM = ("You are the support SUPERVISOR. You have no data tools. Delegate to specialists "
                     "with ask_* tools (in parallel when independent), then write one answer.")


def supervisor_policy(system, messages, tools):
    if not system.startswith("You are the support SUPERVISOR"):
        return specialist_policy(system, messages, tools)
    ex = latest_tool_exchange(messages)
    user = last_user_text(messages)
    if ex is None:
        calls, low = [], user.lower()
        if any(w in low for w in ("signal", "outage", "service")):
            calls.append(("ask_network", {"question": f"Is there an outage? Customer says: {user}"}))
        if any(w in low for w in ("sim", "fraud", "hacked")):
            calls.append(("ask_fraud", {"question": f"Assess SIM-swap risk. Customer says: {user}"}))
        return calls or "How can I help?"
    asked = json.dumps(messages)
    if "ask_billing" not in asked and "credit" in user.lower():
        # Step 2 depends on step 1: billing needs the network team's outage hours.
        network_fact = next((e["content"] for e in ex if e["name"] == "ask_network"), "")
        return [("ask_billing", {"question": f"Customer {PHONE_RE.search(user).group()} wants an outage "
                                             f"credit. Network team says: {network_fact}"})]
    findings = [json.loads(b["content"])["answer"] for m in messages
                if m["role"] == "user" and not isinstance(m["content"], str)
                for b in m["content"] if b.get("type") == "tool_result" and not b.get("is_error")]
    return "Here is what our teams found:\n - " + "\n - ".join(findings)


def demo_supervisor(llm):
    banner("1) SUPERVISOR - specialists are tools; the supervisor keeps control")
    impls = {f"ask_{k}": (lambda question, k=k: {"answer": run_specialist(llm, k, question)})
             for k in SPECIALISTS}
    hooks = AgentHooks(before_tool=lambda n, a: print(f"   supervisor -> {n}"))
    user = ("My phone 555-0142 has no signal in 75001 since this morning, and I got a text that my SIM "
            "was changed. Can I get a credit?")
    print(f"user> {user}")
    res = run_agent(llm, SUPERVISOR_SYSTEM, [{"role": "user", "content": user}], SUPERVISOR_TOOLS, impls,
                    max_steps=5, hooks=hooks)
    print(f"supervisor> {res.output}")
    print(f"   supervisor steps={res.steps}  supervisor token usage={res.usage}")


# ---------------------------------------------------------------------------
# 2. HAND-OFF / SWARM: the active agent changes
# ---------------------------------------------------------------------------

def _transfer_tool(target: str) -> dict:
    return {"name": f"transfer_to_{target}", "description": f"Hand the conversation to the {target} agent.",
            "input_schema": {"type": "object", "properties": {"reason": {"type": "string"}}}}


# name -> (system prompt, data tools, who it may transfer to)
SWARM = {
    "triage": ("You are TRIAGE. Never solve problems yourself: transfer to the right agent.",
               [], ["network", "billing", "fraud"]),
    "network": (SPECIALISTS["network"].system, ["check_outage"], ["billing", "triage"]),
    "billing": (SPECIALISTS["billing"].system, ["get_bill"], ["network", "triage"]),
    "fraud": (SPECIALISTS["fraud"].system, ["check_sim_swap"], ["triage"]),
}


class Handoff(Exception):
    def __init__(self, target: str):
        super().__init__(target)
        self.target = target


def make_swarm_policy(confused: bool):
    def policy(system, messages, tools):
        text = last_user_text(messages).lower()
        if system.startswith("You are TRIAGE"):
            target = "billing" if "bill" in text else "fraud" if "sim" in text else "network"
            return [(f"transfer_to_{target}", {"reason": f"keyword match -> {target}"})]
        if confused and system.startswith("You are the NETWORK"):
            return [("transfer_to_billing", {"reason": "maybe billing?"})]
        if confused and system.startswith("You are the BILLING"):
            return [("transfer_to_network", {"reason": "maybe network?"})]
        return specialist_policy(system, messages, tools)
    return policy


def run_swarm(llm, user: str, max_handoffs: int = 3) -> str:
    active, history, handoffs = "triage", [{"role": "user", "content": user}], 0
    while True:
        system, data_tools, targets = SWARM[active]
        impls = {t: TOOL_IMPLS[t] for t in data_tools}
        schemas = tool_list(*data_tools) + [_transfer_tool(t) for t in targets]

        def before_tool(name, args):
            if name.startswith("transfer_to_"):
                raise Handoff(name.removeprefix("transfer_to_"))  # escapes run_agent on purpose

        try:
            res = run_agent(llm, system, history, schemas, impls, max_steps=4,
                            hooks=AgentHooks(before_tool=before_tool))
            print(f"   [{active}] answered after {handoffs} hand-off(s)")
            return res.output
        except Handoff as h:
            handoffs += 1
            print(f"   handoff #{handoffs}: {active} -> {h.target}")
            if handoffs >= max_handoffs:
                return f"Escalated to a human: {handoffs} hand-offs without resolution."
            active = h.target   # the conversation history travels with the customer


def demo_swarm():
    banner("2) HAND-OFF / SWARM - triage transfers control; max_handoffs stops ping-pong")
    user = "Why is my bill for 555-0199 so high this month?"
    print(f"user> {user}")
    print(f"agent> {run_swarm(get_llm(make_swarm_policy(False)), user)}")
    user = "No signal in 10001 and maybe I was overcharged, phone 555-0199."
    print(f"\nuser> {user}   (network and billing keep passing it back and forth)")
    print(f"agent> {run_swarm(get_llm(make_swarm_policy(True)), user, max_handoffs=4)}")


# ---------------------------------------------------------------------------
# 3. BLACKBOARD: shared state + deterministic controller
# ---------------------------------------------------------------------------

@dataclass
class Blackboard:
    facts: dict = field(default_factory=dict)
    log: list[str] = field(default_factory=list)

    def post(self, source: str, key: str, value):
        self.facts[key] = value
        self.log.append(f"{source:<14} wrote {key} = {value}")


class KnowledgeSource:
    """An expert that fires when its preconditions are on the board.
    In a real system each one could be an LLM agent; the board stays the same."""
    name = "ks"
    needs: tuple = ()
    produces = ""

    def ready(self, bb: Blackboard) -> bool:
        return all(k in bb.facts for k in self.needs) and self.produces not in bb.facts

    def run(self, bb: Blackboard):
        raise NotImplementedError


class AccountKS(KnowledgeSource):
    name, needs, produces = "account", ("phone",), "account"

    def run(self, bb):
        acct = TOOL_IMPLS["get_account"](bb.facts["phone"])
        bb.post(self.name, "account", {"zip": acct["zip"], "tenure_years": acct["tenure_years"]})


class OutageKS(KnowledgeSource):
    name, needs, produces = "network", ("account",), "outage"

    def run(self, bb):
        o = TOOL_IMPLS["check_outage"](bb.facts["account"]["zip"])
        bb.post(self.name, "outage", o["status"] != "no_known_issue")


class SimSwapKS(KnowledgeSource):
    name, needs, produces = "fraud-signals", ("phone",), "sim_swap"

    def run(self, bb):
        s = TOOL_IMPLS["check_sim_swap"](bb.facts["phone"])
        bb.post(self.name, "sim_swap", s.get("swapped", False))


class RiskKS(KnowledgeSource):
    """Domain rule: a SIM swap during a LOCAL outage is usually the customer
    replacing a 'broken' SIM, so it lowers risk. Long tenure lowers it further."""
    name, needs, produces = "risk-scorer", ("sim_swap", "outage", "account"), "risk"

    def run(self, bb):
        score = 0.0
        if bb.facts["sim_swap"]:
            score += 0.7
            if bb.facts["outage"]:
                score -= 0.4
        if bb.facts["account"]["tenure_years"] >= 5:
            score -= 0.1
        level = "high" if score >= 0.6 else "medium" if score >= 0.3 else "low"
        bb.post(self.name, "risk", f"{level} ({score:.1f})")


class DecisionKS(KnowledgeSource):
    name, needs, produces = "decision", ("risk",), "decision"

    def run(self, bb):
        high = bb.facts["risk"].startswith("high")
        bb.post(self.name, "decision", "lock account + call customer" if high else "allow, send outage SMS")


def run_blackboard(phone: str) -> Blackboard:
    bb = Blackboard()
    bb.post("user", "phone", phone)
    # Controller: fixed priority order -> the same input always gives the same trace.
    sources = [AccountKS(), SimSwapKS(), OutageKS(), RiskKS(), DecisionKS()]
    for _ in range(10):
        ready = [ks for ks in sources if ks.ready(bb)]
        if not ready or "decision" in bb.facts:
            break
        ready[0].run(bb)
    return bb


def demo_blackboard():
    banner("3) BLACKBOARD - shared state; a controller picks which expert runs next")
    for phone in ("555-0142", "555-0177"):
        bb = run_blackboard(phone)
        print(f"\ncase {phone}:")
        for line in bb.log:
            print("   " + line)


def main():
    demo_supervisor(get_llm(supervisor_policy))
    demo_swarm()
    demo_blackboard()
    banner("Which pattern when?")
    print("   supervisor : central control, easy to audit, one extra LLM hop per delegation\n"
          "   hand-off   : fewer hops, the specialist talks to the user, needs loop caps\n"
          "   blackboard : many independent experts, deterministic order, easy to replay\n"
          "   single agent with all tools: still the right default until tools/prompts get too big")


if __name__ == "__main__":
    main()
