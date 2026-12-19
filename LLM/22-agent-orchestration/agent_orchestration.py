"""agent_orchestration.py - controlling HOW LLM calls and agents are wired together.

Part A: the five workflow patterns from Anthropic's "Building effective agents"
  1. Prompt chaining      - fixed steps, each LLM call feeds the next, with a GATE
                            (programmatic check) between steps.
  2. Routing              - classify first, then send to a specialised handler.
  3. Parallelization      - sectioning (independent sub-tasks at once, asyncio)
                            and voting (same question N times, majority wins).
  4. Orchestrator-workers - an LLM plans sub-tasks at runtime, workers do them,
                            a synthesiser merges the results.
  5. Evaluator-optimizer  - generator writes, evaluator critiques, loop until it
                            passes or a round cap is hit.

Part B: a mini LangGraph-style state graph (what LangGraph gives you)
  * nodes are functions that return PARTIAL state updates
  * conditional edges choose the next node from the state
  * retries with exponential backoff + jitter for flaky nodes
  * a checkpoint after every node, keyed by thread_id (durable execution)
  * human-in-the-loop: Interrupt pauses the run (credit > $15), resume() continues

Run:  python LLM/22-agent-orchestration/agent_orchestration.py
      USE_CLAUDE=1 python LLM/22-agent-orchestration/agent_orchestration.py
"""

from __future__ import annotations

import asyncio
import copy
import json
import math
import random
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import (OUTAGES, TOOL_IMPLS, banner, get_llm, last_user_text,  # noqa: E402
                    use_claude)


# ---------------------------------------------------------------------------
# One mock "brain" for every LLM call in this file. Each call starts its system
# prompt with a TASK tag so the mock knows which job it is doing.
# ---------------------------------------------------------------------------

VOTE_RNG = random.Random(11)  # seeded so the voting demo is reproducible


def mock_brain(system: str, messages: list[dict], tools: list[dict]):
    text = last_user_text(messages)
    task = system.split("]")[0].strip("[")
    if task == "EXTRACT":
        z = re.search(r"\d{5}", text)
        return json.dumps({"zip_code": z.group() if z else None})
    if task == "DRAFT":
        d = json.loads(text)
        return (f"Service alert for {d['zip_code']}: {d['cause']} is affecting service. "
                f"Crews are working on it; estimated restore in about {d['eta_hours']} hours.")
    if task == "SMS":
        return text.replace("Service alert for", "Alert").replace("Crews are working on it; ", "")[:160]
    if task == "CLASSIFY":
        low = text.lower()
        return ("billing" if any(w in low for w in ("bill", "charge", "refund")) else
                "fraud" if any(w in low for w in ("sim", "hacked", "stolen")) else
                "network" if any(w in low for w in ("signal", "outage", "slow")) else "general")
    if task == "VOTE":
        # A noisy judge: usually right, sometimes not. Voting smooths the noise.
        truth = "fraud" if "gift card" in text.lower() or "verify your pin" in text.lower() else "legit"
        return truth if VOTE_RNG.random() < 0.7 else ("legit" if truth == "fraud" else "fraud")
    if task == "PLAN":
        zips = re.findall(r"\d{5}", text)
        return json.dumps([{"worker": "outage_report", "zip_code": z} for z in zips])
    if task == "SYNTH":
        return "Regional summary: " + " | ".join(json.loads(text))
    if task == "GENERATE":
        attempt = text.count("FEEDBACK:")
        drafts = [
            "Your service is down. We guarantee it will be fixed soon!!! Thank you for being a valued "
            "customer, we really appreciate your patience during this very difficult time for everyone.",
            "Your service is down due to a fiber cut. We guarantee a fix in 6 hours.",
            "Outage in 75001 (fiber cut). Estimated fix: 6 hours. Reply STOP to opt out.",
        ]
        return drafts[min(attempt, len(drafts) - 1)]
    if task == "EVALUATE":
        sms = text.split("SMS:", 1)[-1].strip()
        problems = []
        if len(sms) > 160:
            problems.append(f"too long ({len(sms)} chars > 160)")
        if "guarantee" in sms.lower():
            problems.append("contains a promise ('guarantee')")
        if not re.search(r"\d+ hours", sms):
            problems.append("missing the ETA")
        if "STOP" not in sms:
            problems.append("missing opt-out text")
        return json.dumps({"pass": not problems, "problems": problems})
    return "ok"


LLM = get_llm(mock_brain)


def ask(task: str, user: str, system_extra: str = "") -> str:
    return LLM.chat(f"[{task}] {system_extra}", [{"role": "user", "content": user}]).text.strip()


# ---------------------------------------------------------------------------
# Part A: workflow patterns
# ---------------------------------------------------------------------------

def prompt_chaining(message: str) -> str:
    print(f"input: {message!r}")
    step1 = json.loads(ask("EXTRACT", message, "Extract the zip code. Reply JSON {\"zip_code\": ...}"))
    print(f"  step 1 extract -> {step1}")
    if not step1["zip_code"] or step1["zip_code"] not in OUTAGES:      # GATE: stop early
        return f"  gate failed: no known outage for {step1['zip_code']} -> stop, no LLM calls wasted"
    outage = TOOL_IMPLS["check_outage"](step1["zip_code"])
    draft = ask("DRAFT", json.dumps(outage), "Write a customer notice from these facts.")
    print(f"  step 2 draft   -> {draft}")
    if str(outage["eta_hours"]) not in draft:                           # GATE: grounded?
        return "  gate failed: draft lost the ETA"
    sms = ask("SMS", draft, "Shorten to an SMS of max 160 characters.")
    print(f"  step 3 sms     -> {sms} ({len(sms)} chars)")
    return "  chain complete"


HANDLERS: dict[str, Callable[[str], str]] = {
    "network": lambda m: "-> network flow: check_outage + ETA",
    "billing": lambda m: "-> billing flow: get_bill + credit policy (cheaper model is fine)",
    "fraud": lambda m: "-> fraud flow: lock account, strongest model, human review",
    "general": lambda m: "-> FAQ flow: retrieval over help articles",
}


def routing(messages: list[str]):
    for m in messages:
        label = ask("CLASSIFY", m, "Classify into network|billing|fraud|general. One word.")
        print(f"  {m[:52]:<52} => {label:<8} {HANDLERS.get(label, HANDLERS['general'])(m)}")


async def sectioning(phone: str):
    """Independent checks run concurrently: latency = slowest call, not the sum."""
    async def run(name: str, fn, *args):
        await asyncio.sleep(0.05)  # stands in for network latency of an LLM/tool call
        return name, fn(*args)

    acct = TOOL_IMPLS["get_account"](phone)
    t0 = time.perf_counter()
    results = await asyncio.gather(
        run("outage", TOOL_IMPLS["check_outage"], acct["zip"]),
        run("bill", TOOL_IMPLS["get_bill"], phone),
        run("sim", TOOL_IMPLS["check_sim_swap"], phone),
    )
    elapsed = (time.perf_counter() - t0) * 1000
    for name, r in results:
        print(f"  {name:<6} {json.dumps(r)[:90]}")
    print(f"  3 checks in {elapsed:.0f} ms (sequential would be ~150 ms)")


def voting(message: str, n: int = 5) -> str:
    votes = [ask("VOTE", message, "Is this SMS a fraud attempt? Answer fraud or legit.") for _ in range(n)]
    tally = Counter(votes)
    winner, count = tally.most_common(1)[0]
    print(f"  votes={votes} -> {winner} ({count}/{n})")
    p = 0.3  # error rate of one judge in this mock
    p_major = sum(math.comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n // 2 + 1, n + 1))
    print(f"  one judge is wrong {p:.0%} of the time; a majority of {n} is wrong {p_major:.1%} "
          f"(if errors are independent - real LLM samples are correlated, so gains are smaller)")
    return winner


def orchestrator_workers(request: str) -> str:
    plan = json.loads(ask("PLAN", request, "Break the request into worker sub-tasks. JSON list."))
    print(f"  orchestrator planned {len(plan)} sub-tasks (decided at runtime): {plan}")
    outputs = []
    for sub in plan:                       # workers (could run in parallel)
        o = TOOL_IMPLS["check_outage"](sub["zip_code"])
        outputs.append(f"{o['zip_code']}: {o['status']}" + (f", ETA {o['eta_hours']}h" if "eta_hours" in o else ""))
        print(f"    worker[{sub['worker']}] {outputs[-1]}")
    return ask("SYNTH", json.dumps(outputs), "Merge worker outputs into one summary.")


def evaluator_optimizer(max_rounds: int = 4) -> str:
    feedback = ""
    for rnd in range(1, max_rounds + 1):
        sms = ask("GENERATE", "Write an outage SMS for zip 75001, fiber cut, ETA 6 hours." + feedback)
        verdict = json.loads(ask("EVALUATE", f"SMS: {sms}", "Check: <=160 chars, ETA, no promises, opt-out."))
        print(f"  round {rnd}: {sms[:70]}{'...' if len(sms) > 70 else ''}")
        print(f"           evaluator -> {verdict}")
        if verdict["pass"]:
            return sms
        feedback += "\nFEEDBACK: fix " + "; ".join(verdict["problems"])
    return "round cap reached -> send to a human copywriter"


# ---------------------------------------------------------------------------
# Part B: a mini LangGraph
# ---------------------------------------------------------------------------

START, END = "__start__", "__end__"


class Interrupt(Exception):
    """Raised inside a node to pause the graph and ask a human."""

    def __init__(self, question: str):
        super().__init__(question)
        self.question = question


class TransientError(Exception):
    pass


@dataclass
class RetryPolicy:
    max_attempts: int = 3
    initial_delay: float = 0.02
    backoff: float = 2.0
    jitter: float = 0.25  # +/- 25% randomness so many clients do not retry in lockstep


@dataclass
class Checkpoint:
    step: int
    node: str
    state: dict
    next: str


class MemorySaver:
    """Checkpointer. LangGraph ships SQLite/Postgres versions of exactly this."""

    def __init__(self):
        self.threads: dict[str, list[Checkpoint]] = {}

    def put(self, thread_id: str, cp: Checkpoint):
        self.threads.setdefault(thread_id, []).append(cp)

    def latest(self, thread_id: str) -> Checkpoint | None:
        return (self.threads.get(thread_id) or [None])[-1]


@dataclass
class StateGraph:
    nodes: dict[str, Callable[[dict], dict]] = field(default_factory=dict)
    edges: dict[str, str] = field(default_factory=dict)
    conditional: dict[str, Callable[[dict], str]] = field(default_factory=dict)
    retry: dict[str, RetryPolicy] = field(default_factory=dict)

    def add_node(self, name: str, fn: Callable[[dict], dict], retry: RetryPolicy | None = None):
        self.nodes[name] = fn
        if retry:
            self.retry[name] = retry

    def add_edge(self, src: str, dst: str):
        self.edges[src] = dst

    def add_conditional_edges(self, src: str, router: Callable[[dict], str]):
        self.conditional[src] = router

    def compile(self, checkpointer: MemorySaver) -> "CompiledGraph":
        return CompiledGraph(self, checkpointer)


class CompiledGraph:
    def __init__(self, g: StateGraph, saver: MemorySaver):
        self.g, self.saver = g, saver
        self.rng = random.Random(42)

    def _next(self, node: str, state: dict) -> str:
        if node in self.g.conditional:
            return self.g.conditional[node](state)
        return self.g.edges.get(node, END)

    def _run_node(self, name: str, state: dict) -> dict:
        policy = self.g.retry.get(name, RetryPolicy(max_attempts=1))
        delay = policy.initial_delay
        for attempt in range(1, policy.max_attempts + 1):
            try:
                return self.g.nodes[name](state)
            except TransientError as e:
                if attempt == policy.max_attempts:
                    raise
                sleep = delay * (1 + self.rng.uniform(-policy.jitter, policy.jitter))
                print(f"     ! {name} attempt {attempt} failed ({e}); backoff {delay * 1000:.0f} ms "
                      f"+ jitter -> sleep {sleep * 1000:.0f} ms")
                time.sleep(sleep)
                delay *= policy.backoff
        raise RuntimeError("unreachable")

    def invoke(self, state: dict | None, thread_id: str, resume: Any = None) -> dict:
        cp = self.saver.latest(thread_id)
        if cp and cp.next != END:                       # resume from the last checkpoint
            state, node, step = copy.deepcopy(cp.state), cp.next, cp.step
            if resume is not None:
                state["human_decision"] = resume
            print(f"   resuming thread {thread_id} at node '{node}' (checkpoint step {step})")
        else:
            node, step = self._next(START, state), 0
        while node != END:
            try:
                update = self._run_node(node, state)
            except Interrupt as i:
                self.saver.put(thread_id, Checkpoint(step, f"{node}(paused)", copy.deepcopy(state), node))
                print(f"   INTERRUPT at '{node}': {i.question}")
                return {**state, "__interrupt__": i.question}
            state = {**state, **update}                 # nodes return PARTIAL updates
            step += 1
            nxt = self._next(node, state)
            self.saver.put(thread_id, Checkpoint(step, node, copy.deepcopy(state), nxt))
            print(f"   step {step}: {node:<14} update={update}  -> next={nxt}")
            node = nxt
        return state


FLAKY = {"calls": 0}


def build_credit_graph(saver: MemorySaver) -> CompiledGraph:
    def classify(s):
        return {"intent": ask("CLASSIFY", s["message"], "network|billing|fraud|general")}

    def lookup_outage(s):
        FLAKY["calls"] += 1
        if FLAKY["calls"] <= 2:                         # the outage API times out twice
            raise TransientError("outage API timeout")
        o = TOOL_IMPLS["check_outage"](s["zip_code"])
        return {"outage_hours": o.get("eta_hours", 0)}

    def compute_credit(s):
        return {"credit": float(s.get("requested_credit") or 2 * s.get("outage_hours", 0))}

    def approval(s):
        if s["credit"] > 15 and "human_decision" not in s:
            raise Interrupt(f"Approve a ${s['credit']:.2f} credit for {s['phone']}?")
        return {"approved": s["credit"] <= 15 or s.get("human_decision") == "approve"}

    def apply_credit(s):
        r = TOOL_IMPLS["issue_credit"](s["phone"], s["credit"], "outage credit")
        return {"credit_id": r["credit_id"]}

    def reply(s):
        if s.get("credit_id"):
            return {"reply": f"Applied ${s['credit']:.2f} credit ({s['credit_id']})."}
        if s.get("intent") != "network":
            return {"reply": "Routed to the general queue."}
        return {"reply": "Credit was not approved; a supervisor will follow up."}

    g = StateGraph()
    g.add_node("classify", classify)
    g.add_node("lookup_outage", lookup_outage, retry=RetryPolicy(max_attempts=4))
    g.add_node("compute_credit", compute_credit)
    g.add_node("approval", approval)
    g.add_node("apply_credit", apply_credit)
    g.add_node("reply", reply)
    g.add_edge(START, "classify")
    g.add_conditional_edges("classify", lambda s: "lookup_outage" if s["intent"] == "network" else "reply")
    g.add_edge("lookup_outage", "compute_credit")
    g.add_edge("compute_credit", "approval")
    g.add_conditional_edges("approval", lambda s: "apply_credit" if s["approved"] else "reply")
    g.add_edge("apply_credit", "reply")
    g.add_edge("reply", END)
    return g.compile(saver)


def main():
    if use_claude():
        print("(USE_CLAUDE=1: workflow steps call Claude; outputs will differ from the saved run)")

    banner("A1) Prompt chaining with gates")
    print(prompt_chaining("Customer in 75001 says nothing works"))
    print(prompt_chaining("Customer in 30301 says data is slow"))

    banner("A2) Routing - classify once, then a specialised flow")
    routing(["My bill has a $20 charge I don't know", "No signal at home since 8am",
             "Someone swapped my SIM, I think I'm hacked", "How do I set up voicemail?"])

    banner("A3) Parallelization - sectioning with asyncio.gather")
    asyncio.run(sectioning("555-0142"))
    banner("A3) Parallelization - voting (5 noisy judges, majority wins)")
    voting("URGENT: verify your PIN and pay with a gift card to keep your line active")

    banner("A4) Orchestrator-workers - the plan is decided at runtime")
    print("  " + orchestrator_workers("Status report for zips 75001, 10001 and 94105 for the exec team"))

    banner("A5) Evaluator-optimizer - generate, critique, repeat (round cap 4)")
    print("  final SMS: " + evaluator_optimizer())

    banner("B) Mini state graph - retries, checkpoints, conditional edges, human-in-the-loop")
    saver = MemorySaver()
    graph = build_credit_graph(saver)

    print("\nthread A: small credit, flaky outage API (retries with backoff + jitter)")
    out = graph.invoke({"message": "No signal since this morning", "phone": "555-0142",
                        "zip_code": "75001", "requested_credit": 10}, thread_id="A")
    print(f"   final reply: {out['reply']}")

    print("\nthread B: $25 credit needs a human (> $15 threshold)")
    out = graph.invoke({"message": "Signal outage all day, I want $25 back", "phone": "555-0199",
                        "zip_code": "10001", "requested_credit": 25}, thread_id="B")
    print(f"   paused: {out.get('__interrupt__')}   (state is saved; the process could even restart)")
    print("   ... supervisor clicks APPROVE ...")
    out = graph.invoke(None, thread_id="B", resume="approve")
    print(f"   final reply: {out['reply']}")

    print("\nthread C: billing question takes the other branch")
    out = graph.invoke({"message": "Why is my bill so high?", "phone": "555-0177", "zip_code": "94105"},
                       thread_id="C")
    print(f"   final reply: {out['reply']}")

    print("\ncheckpoint history (time travel / audit):")
    for tid, cps in saver.threads.items():
        print(f"   thread {tid}: " + " -> ".join(f"{c.node}@{c.step}" for c in cps))


if __name__ == "__main__":
    main()
