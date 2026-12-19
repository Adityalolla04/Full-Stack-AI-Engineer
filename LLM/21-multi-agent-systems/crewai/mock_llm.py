"""mock_llm.py - an offline LLM for CrewAI, built by subclassing crewai's BaseLLM.

Without an API key the crew still runs end to end: CrewAI builds the real prompts
(role/goal/backstory, task, tool list, ReAct format), parses our "Thought / Action
/ Action Input / Final Answer" text, executes the REAL tools and passes outputs
between tasks. Only the "thinking" is scripted.

BaseLLM contract (crewai 1.x): implement call(messages, tools, callbacks,
available_functions, from_task, from_agent, response_model) -> str.
Because this class does not implement supports_function_calling(), CrewAI uses
its text-based ReAct protocol (the same path used by models without native tools).
"""

from __future__ import annotations

import json
import re
from typing import Any

from crewai.llms.base_llm import BaseLLM

PHONE_RE = re.compile(r"555-\d{4}")
ZIP_RE = re.compile(r"zip(?: code)? (\d{5})", re.I)


DELEGATIONS: list[str] = []   # printed by main.py to show the manager's choices


def _flatten(messages: Any) -> str:
    if isinstance(messages, str):
        return messages
    parts = []
    for m in messages:
        c = m.get("content", "")
        parts.append(c if isinstance(c, str) else json.dumps(c))
    return "\n".join(parts)


def _observations(text: str) -> list[dict]:
    """Every JSON tool result CrewAI fed back to us as 'Observation: {...}'."""
    found = []
    for raw in re.findall(r"Observation:\s*(\{.*?\})\s*(?:\n|$)", text, re.S):
        try:
            found.append(json.loads(raw))
        except json.JSONDecodeError:
            pass
    return found


def _act(thought: str, tool: str, args: dict) -> str:
    return f"Thought: {thought}\nAction: {tool}\nAction Input: {json.dumps(args)}"


def _final(answer: str) -> str:
    return f"Thought: I now know the final answer\nFinal Answer: {answer}"


class OfflineMockLLM(BaseLLM):
    """Deterministic stand-in for Claude. Behaviour is chosen by the calling agent's role."""

    def __init__(self, **kwargs: Any):
        super().__init__(model="offline-mock", **kwargs)

    def call(self, messages, tools=None, callbacks=None, available_functions=None,
             from_task=None, from_agent=None, response_model=None):
        reply = self._reply(messages, from_agent)
        # Report estimated usage so crew.kickoff() token totals are not zero.
        prompt = (len(_flatten(messages)) + 3) // 4
        completion = (len(reply) + 3) // 4
        self._track_token_usage_internal({"prompt_tokens": prompt, "completion_tokens": completion,
                                          "total_tokens": prompt + completion})
        return reply

    def get_input_tokens_count(self, messages, tools=None, response_model=None) -> int:
        return (len(_flatten(messages)) + 3) // 4   # same estimate, without the warning log

    def _reply(self, messages, from_agent) -> str:
        text = _flatten(messages)
        role = getattr(from_agent, "role", "") or ""
        phone = (PHONE_RE.search(text) or re.search("", "")).group() or "555-0142"
        zm = ZIP_RE.search(text)
        zip_code = zm.group(1) if zm else "75001"
        obs = _observations(text)

        if role == "Network Specialist":
            if not obs:
                return _act("I must check the outage map before answering.", "check_outage",
                            {"zip_code": zip_code})
            o = obs[-1]
            if o.get("status") == "no_known_issue":
                return _final(f"No known outage in zip {zip_code}.")
            return _final(f"Outage confirmed in zip {o['zip_code']}: {o['status']} caused by "
                          f"{o['cause']}, ETA {o['eta_hours']} hours, {o['affected_customers']} "
                          "customers affected.")

        if role == "Billing Specialist":
            bill = next((o for o in obs if "amount_due" in o), None)
            if bill is None:
                return _act("I need the current bill first.", "get_bill", {"phone": phone})
            eta = re.search(r"ETA (\d+) hours", text)
            hours = int(eta.group(1)) if eta else 0
            credit = min(2 * hours, 15)
            return _final(f"Amount due ${bill['amount_due']:.2f}, due {bill['due_date']}. "
                          f"Recommended credit: ${credit} ({hours} outage hours x $2, cap $15).")

        if role == "Fraud Analyst":
            swap = next((o for o in obs if "swapped" in o), None)
            if swap is None:
                return _act("Check the SIM swap history.", "check_sim_swap", {"phone": phone})
            outage = "Outage confirmed" in text
            if not swap["swapped"]:
                return _final("No recent SIM swap. Fraud risk: low.")
            risk = "low" if outage else "high"
            why = ("the swap happened in an active outage zone, so the customer was most likely "
                   "trying to restore service" if outage else "no outage explains the swap")
            return _final(f"SIM swapped {swap['hours_ago']}h ago via {swap['channel']}. "
                          f"Fraud risk: {risk}, because {why}.")

        if role == "Support Lead":
            eta = re.search(r"ETA (\d+) hours", text)
            credit = re.search(r"Recommended credit: \$(\d+)", text)
            risk = re.search(r"Fraud risk: (low|medium|high)", text)
            report = {
                "customer_phone": phone,
                "outage_confirmed": "Outage confirmed" in text,
                "outage_eta_hours": int(eta.group(1)) if eta else None,
                "fraud_risk": risk.group(1) if risk else "medium",
                "recommended_credit_usd": float(credit.group(1)) if credit else 0.0,
                "next_actions": (["Apply the recommended outage credit",
                                  "Keep SIM-swap monitoring on for 72h",
                                  "Send the SMS update to the customer"] if "Outage confirmed" in text else
                                 ["Lock the account and require ID verification",
                                  "Reverse the SIM swap pending verification",
                                  "Call the customer on their verified backup number"]),
                "customer_sms": (f"We're sorry: a fiber cut is affecting service in your area. "
                                 f"Repairs are estimated within {eta.group(1)} hours. "
                                 "We've added a credit to your bill." if eta else
                                 "For your security we paused changes to your line. Please visit a "
                                 "store with photo ID or call us from your backup number."),
            }
            return _final(json.dumps(report))

        # Hierarchical process: CrewAI creates a "Crew Manager" agent whose tools are
        # "Delegate work to coworker" and "Ask question to coworker". The manager owns
        # every task and picks the coworker for it; here we pick by the task's topic.
        if "Manager" in role:
            user_msg = next(m["content"] for m in messages if m["role"] == "user")
            task_desc = user_msg.split("Current Task:")[-1].split("This is the expected criteria")[0].strip()
            ctx = ""
            if "This is the context you're working with:" in user_msg:
                ctx = user_msg.split("This is the context you're working with:")[-1].split("Begin!")[0].strip()
            low = task_desc.lower()
            coworker = ("Support Lead" if "case report" in low else
                        "Network Specialist" if "outage map" in low else
                        "Billing Specialist" if "bill" in low else
                        "Fraud Analyst")
            replies = [m["content"] for m in messages if m["role"] == "assistant"]
            if not replies:
                DELEGATIONS.append(f"manager -> {coworker}: {task_desc[:70]}...")
                return _act(f"This task belongs to the {coworker}; delegate it with full context.",
                            "delegate_work_to_coworker",
                            {"task": task_desc, "context": ctx or task_desc, "coworker": coworker})
            # The coworker's answer came back as the Observation of our delegation.
            return _final(replies[-1].split("Observation:")[-1].strip())

        return _final("Done.")

    def supports_stop_words(self) -> bool:
        return False

    def get_context_window_size(self) -> int:
        return 200_000
