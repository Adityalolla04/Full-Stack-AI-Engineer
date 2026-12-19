"""common.py - shared building blocks for the agent concepts (folders 20-25).

Everything here is deliberately small and readable so you can explain it in an
interview. It contains:

  1. A fake telecom support backend (synthetic data only, phones 555-xxxx).
  2. Tool schemas in the Anthropic Messages API format + the Python functions.
  3. Two interchangeable "LLMs":
       * MockLLM   - deterministic, rule-based, runs offline (the default).
       * ClaudeLLM - the real Anthropic SDK, used when USE_CLAUDE=1.
  4. run_agent(): a hand-written agent loop (the thing frameworks hide from you),
     with lifecycle hooks: before_llm, after_llm, before_tool, after_tool.

The concept scripts import this file. Each script adds the LLM folder to
sys.path first, so you can run any of them from anywhere:

    python LLM/20-agent-memory/agent_memory.py
    USE_CLAUDE=1 python LLM/20-agent-memory/agent_memory.py   # needs ANTHROPIC_API_KEY
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass, field
from typing import Any, Callable

MODEL = "claude-opus-5-5"

# ---------------------------------------------------------------------------
# 1. Fake telecom backend (synthetic data)
# ---------------------------------------------------------------------------

ACCOUNTS = {
    "555-0142": {"account_id": "A-1001", "name": "Priya Shah", "plan": "Unlimited Plus",
                 "zip": "75001", "autopay": True, "tenure_years": 6},
    "555-0199": {"account_id": "A-1002", "name": "Marcus Lee", "plan": "Basic 5GB",
                 "zip": "10001", "autopay": False, "tenure_years": 1},
    "555-0177": {"account_id": "A-1003", "name": "Dana Ortiz", "plan": "Family 4 Lines",
                 "zip": "94105", "autopay": True, "tenure_years": 3},
}

OUTAGES = {
    "75001": {"status": "major_outage", "cause": "fiber cut", "eta_hours": 6,
              "affected_customers": 1240, "started": "2026-12-19T08:15Z"},
    "10001": {"status": "degraded", "cause": "network congestion", "eta_hours": 2,
              "affected_customers": 310, "started": "2026-12-19T09:40Z"},
}

BILLS = {
    "555-0142": {"amount_due": 85.00, "due_date": "2027-01-05",
                 "line_items": [["Unlimited Plus", 75.00], ["Device protection", 10.00]]},
    "555-0199": {"amount_due": 62.50, "due_date": "2026-12-28",
                 "line_items": [["Basic 5GB", 35.00], ["Overage 2GB", 20.00], ["Late fee", 7.50]]},
    "555-0177": {"amount_due": 160.00, "due_date": "2027-01-02",
                 "line_items": [["Family 4 Lines", 140.00], ["International pack", 20.00]]},
}

SIM_SWAPS = {
    # Priya lives in the 75001 outage zone: a SIM swap there is often a customer
    # trying to "fix" a dead phone -> lower risk. Dana has no outage -> higher risk.
    "555-0142": {"swapped": True, "hours_ago": 2, "channel": "retail store"},
    "555-0177": {"swapped": True, "hours_ago": 1, "channel": "online"},
    "555-0199": {"swapped": False},
}

CREDIT_LEDGER: list[dict] = []


class ToolError(Exception):
    """Raised by a tool for bad input. The agent loop turns it into is_error."""


def _require_phone(phone: str) -> dict:
    if phone not in ACCOUNTS:
        raise ToolError(f"No account for phone {phone!r}. Phones look like 555-0142.")
    return ACCOUNTS[phone]


def check_outage(zip_code: str) -> dict:
    if not re.fullmatch(r"\d{5}", str(zip_code)):
        raise ToolError(f"zip_code must be 5 digits, got {zip_code!r}")
    return {"zip_code": zip_code, **OUTAGES.get(zip_code, {"status": "no_known_issue"})}


def get_account(phone: str) -> dict:
    return {"phone": phone, **_require_phone(phone)}


def get_bill(phone: str) -> dict:
    _require_phone(phone)
    return {"phone": phone, **BILLS[phone]}


def issue_credit(phone: str, amount: float, reason: str) -> dict:
    _require_phone(phone)
    amount = float(amount)
    if amount <= 0 or amount > 100:
        raise ToolError("amount must be between 0 and 100 dollars")
    entry = {"credit_id": f"CR-{len(CREDIT_LEDGER) + 1:04d}", "phone": phone,
             "amount": round(amount, 2), "reason": reason, "status": "applied"}
    CREDIT_LEDGER.append(entry)
    return entry


def check_sim_swap(phone: str) -> dict:
    _require_phone(phone)
    return {"phone": phone, **SIM_SWAPS.get(phone, {"swapped": False})}


TOOL_IMPLS: dict[str, Callable[..., dict]] = {
    "check_outage": check_outage,
    "get_account": get_account,
    "get_bill": get_bill,
    "issue_credit": issue_credit,
    "check_sim_swap": check_sim_swap,
}

_PHONE = {"type": "string", "description": "Customer phone number, format 555-0142"}

TOOLS: dict[str, dict] = {
    "check_outage": {
        "name": "check_outage",
        "description": "Check for a known network outage in a US zip code. Use for no signal / "
                       "slow data / service down questions.",
        "input_schema": {"type": "object", "required": ["zip_code"],
                         "properties": {"zip_code": {"type": "string", "description": "5-digit zip"}}},
    },
    "get_account": {
        "name": "get_account",
        "description": "Look up a customer's account: name, plan, zip, autopay, tenure.",
        "input_schema": {"type": "object", "required": ["phone"], "properties": {"phone": _PHONE}},
    },
    "get_bill": {
        "name": "get_bill",
        "description": "Get the current bill: amount due, due date and line items.",
        "input_schema": {"type": "object", "required": ["phone"], "properties": {"phone": _PHONE}},
    },
    "issue_credit": {
        "name": "issue_credit",
        "description": "Apply a one-time bill credit in US dollars. Side effect: changes money. "
                       "Only after the customer's issue is verified.",
        "input_schema": {"type": "object", "required": ["phone", "amount", "reason"],
                         "properties": {"phone": _PHONE,
                                        "amount": {"type": "number", "description": "USD, 0-100"},
                                        "reason": {"type": "string"}}},
    },
    "check_sim_swap": {
        "name": "check_sim_swap",
        "description": "Check whether the SIM for this phone was recently swapped (fraud signal).",
        "input_schema": {"type": "object", "required": ["phone"], "properties": {"phone": _PHONE}},
    },
}


def tool_list(*names: str) -> list[dict]:
    return [TOOLS[n] for n in names]


# ---------------------------------------------------------------------------
# 2. LLM response type (same shape as the Anthropic SDK, but plain dicts)
# ---------------------------------------------------------------------------

@dataclass
class LLMResponse:
    content: list[dict]            # [{"type": "text", ...}, {"type": "tool_use", ...}]
    stop_reason: str               # "end_turn" | "tool_use" | "max_tokens" | "refusal"
    usage: dict = field(default_factory=lambda: {"input_tokens": 0, "output_tokens": 0})
    model: str = "mock"

    @property
    def text(self) -> str:
        return content_text(self.content)

    @property
    def tool_uses(self) -> list[dict]:
        return [b for b in self.content if b.get("type") == "tool_use"]


def est_tokens(obj: Any) -> int:
    """~4 characters per token. Production: use the API's count_tokens endpoint."""
    text = obj if isinstance(obj, str) else json.dumps(obj, default=str)
    return max(1, len(text) // 4)


def content_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    return "".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")


def last_user_text(messages: list[dict]) -> str:
    """Text of the most recent user turn that is a real user message (not tool results)."""
    for m in reversed(messages):
        if m["role"] != "user":
            continue
        if isinstance(m["content"], str):
            return m["content"]
        text = content_text(m["content"])
        if text:
            return text
    return ""


def latest_tool_exchange(messages: list[dict]) -> list[dict] | None:
    """If the last message holds tool results, return [{name, input, content, is_error}]."""
    if not messages or messages[-1]["role"] != "user" or isinstance(messages[-1]["content"], str):
        return None
    results = [b for b in messages[-1]["content"] if b.get("type") == "tool_result"]
    if not results:
        return None
    calls = {}
    if len(messages) >= 2 and messages[-2]["role"] == "assistant":
        calls = {b["id"]: b for b in messages[-2]["content"] if b.get("type") == "tool_use"}
    out = []
    for r in results:
        call = calls.get(r["tool_use_id"], {})
        out.append({"name": call.get("name", "?"), "input": call.get("input", {}),
                    "content": r["content"], "is_error": r.get("is_error", False)})
    return out


def latest_tool_results(messages: list[dict]) -> list[str] | None:
    ex = latest_tool_exchange(messages)
    return None if ex is None else [e["content"] for e in ex]


def tool_names_used(messages: list[dict]) -> list[str]:
    return [b["name"] for m in messages if m["role"] == "assistant" and not isinstance(m["content"], str)
            for b in m["content"] if b.get("type") == "tool_use"]


# ---------------------------------------------------------------------------
# 3a. MockLLM - deterministic stand-in so every demo runs offline
# ---------------------------------------------------------------------------

Policy = Callable[[str, list[dict], list[dict]], Any]


class MockLLM:
    """Wraps a policy(system, messages, tools) function.

    The policy returns one of:
      * str                          -> final text answer (stop_reason "end_turn")
      * [(tool_name, input), ...]    -> tool calls (stop_reason "tool_use")
      * ("text", [(name, input)])    -> text plus tool calls
      * {"refusal": "..."}           -> stop_reason "refusal"
    """

    name = "mock"

    def __init__(self, policy: Policy):
        self.policy = policy
        self._ids = 0
        self.calls = 0

    def chat(self, system: str, messages: list[dict], tools: list[dict] | None = None,
             max_tokens: int = 1024) -> LLMResponse:
        self.calls += 1
        out = self.policy(system, messages, tools or [])
        content: list[dict] = []
        stop = "end_turn"
        if isinstance(out, dict) and "refusal" in out:
            content, stop = [{"type": "text", "text": out["refusal"]}], "refusal"
        else:
            text, calls = "", []
            if isinstance(out, str):
                text = out
            elif isinstance(out, tuple) and len(out) == 2 and isinstance(out[0], str):
                text, calls = out
            else:
                calls = list(out)
            if text:
                content.append({"type": "text", "text": text})
            for name, args in calls:
                self._ids += 1
                content.append({"type": "tool_use", "id": f"toolu_mock_{self._ids:03d}",
                                "name": name, "input": args})
            if calls:
                stop = "tool_use"
        usage = {"input_tokens": est_tokens(system) + est_tokens(messages) + est_tokens(tools or []),
                 "output_tokens": est_tokens(content)}
        return LLMResponse(content, stop, usage, model="mock")


# ---------------------------------------------------------------------------
# 3b. ClaudeLLM - the real thing (only used when USE_CLAUDE=1)
# ---------------------------------------------------------------------------

class ClaudeLLM:
    name = "claude"

    def __init__(self, model: str = MODEL):
        import anthropic  # imported lazily so the offline demos need no SDK
        self.client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
        self.model = model
        self.calls = 0

    def chat(self, system: str, messages: list[dict], tools: list[dict] | None = None,
             max_tokens: int = 1024) -> LLMResponse:
        self.calls += 1
        kwargs: dict[str, Any] = {"model": self.model, "max_tokens": max_tokens,
                                  "system": system, "messages": messages}
        if tools:
            kwargs["tools"] = tools
        r = self.client.messages.create(**kwargs)
        # Keep every block (text, tool_use, thinking...) so it can be sent back verbatim.
        content = [b.model_dump(exclude_none=True) for b in r.content]
        return LLMResponse(content, r.stop_reason,
                           {"input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens},
                           model=r.model)


def use_claude() -> bool:
    return os.environ.get("USE_CLAUDE") == "1"


def get_llm(policy: Policy):
    return ClaudeLLM() if use_claude() else MockLLM(policy)


# ---------------------------------------------------------------------------
# 4. The agent loop
# ---------------------------------------------------------------------------

class ToolDenied(Exception):
    """Raise from a before_tool hook to block a tool call (guardrails, approvals)."""


@dataclass
class AgentHooks:
    before_llm: Callable[[str, list[dict]], None] | None = None
    after_llm: Callable[[LLMResponse], None] | None = None
    before_tool: Callable[[str, dict], None] | None = None          # may raise ToolDenied
    after_tool: Callable[[str, dict, str, bool], None] | None = None  # name, input, result, is_error


@dataclass
class AgentResult:
    output: str
    messages: list[dict]
    tool_calls: list[dict]
    steps: int
    stop_reason: str
    usage: dict


def run_agent(llm, system: str, messages: list[dict], tools: list[dict],
              tool_impls: dict[str, Callable[..., dict]], max_steps: int = 6,
              hooks: AgentHooks | None = None, verbose: bool = False) -> AgentResult:
    """Model proposes -> your code executes -> results go back -> repeat.

    Rules of the Messages API tool-use protocol that this loop follows:
      * Append the FULL assistant content (text + tool_use blocks) to history.
      * Return every tool_result of one turn in ONE user message, matched by id.
      * Tool failures are returned as tool_result with is_error=True, so the
        model can recover (retry with fixed args, ask the user, give up).
      * Stop on end_turn, refusal, max_tokens, or when max_steps is reached.
    """
    hooks = hooks or AgentHooks()
    msgs = list(messages)
    calls: list[dict] = []
    usage = {"input_tokens": 0, "output_tokens": 0}

    for step in range(1, max_steps + 1):
        if hooks.before_llm:
            hooks.before_llm(system, msgs)
        resp = llm.chat(system, msgs, tools)
        usage["input_tokens"] += resp.usage.get("input_tokens", 0)
        usage["output_tokens"] += resp.usage.get("output_tokens", 0)
        if hooks.after_llm:
            hooks.after_llm(resp)
        msgs.append({"role": "assistant", "content": resp.content})

        if resp.stop_reason != "tool_use":
            return AgentResult(resp.text, msgs, calls, step, resp.stop_reason, usage)

        results = []
        for block in resp.tool_uses:
            name, args = block["name"], block.get("input", {})
            calls.append({"name": name, "input": args})
            if verbose:
                print(f"   -> tool {name}({args})")
            is_error = False
            try:
                if hooks.before_tool:
                    hooks.before_tool(name, args)
                if name not in tool_impls:
                    raise ToolError(f"Unknown tool {name!r}")
                content = json.dumps(tool_impls[name](**args))
            except ToolDenied as e:
                content, is_error = f"DENIED: {e}", True
            except ToolError as e:
                content, is_error = f"ERROR: {e}", True
            except Exception as e:  # a crashing tool must never crash the agent loop
                content, is_error = f"ERROR: {type(e).__name__}: {e}", True
            if hooks.after_tool:
                hooks.after_tool(name, args, content, is_error)
            result = {"type": "tool_result", "tool_use_id": block["id"], "content": content}
            if is_error:
                result["is_error"] = True
            results.append(result)
        msgs.append({"role": "user", "content": results})

    return AgentResult("Stopped: step limit reached before a final answer.", msgs, calls,
                       max_steps, "max_steps", usage)


# ---------------------------------------------------------------------------
# 5. A reusable mock policy for "general telecom support" + helpers
# ---------------------------------------------------------------------------

PHONE_RE = re.compile(r"555-\d{4}")
ZIP_RE = re.compile(r"\b\d{5}\b")


def describe(name: str, content: str, is_error: bool = False) -> str:
    """Turn one tool result into a short sentence (used by mock answers)."""
    if is_error:
        return f"{name} failed ({content})"
    try:
        d = json.loads(content)
    except (json.JSONDecodeError, TypeError):
        return str(content)
    if not isinstance(d, dict):
        return str(d)
    if "error" in d:
        return f"{name} failed ({d['error']})"
    if name == "check_outage":
        if d.get("status") == "no_known_issue":
            return f"No known outage in {d['zip_code']}"
        return (f"{d['status'].replace('_', ' ')} in {d['zip_code']} caused by {d['cause']}, "
                f"estimated fix in {d['eta_hours']} hours")
    if name == "get_bill":
        return f"Bill for {d['phone']}: ${d['amount_due']:.2f} due {d['due_date']}"
    if name == "get_account":
        return f"Account {d['account_id']} ({d['name']}, {d['plan']}, zip {d['zip']})"
    if name == "issue_credit":
        return f"Credit {d['credit_id']} of ${d['amount']:.2f} applied to {d['phone']}"
    if name == "check_sim_swap":
        if d.get("swapped"):
            return f"SIM for {d['phone']} was swapped {d['hours_ago']}h ago via {d['channel']}"
        return f"No recent SIM swap for {d['phone']}"
    return json.dumps(d)


def keyword_policy(system: str, messages: list[dict], tools: list[dict]):
    """Pretend-LLM for a single support agent: route by keywords, then summarise."""
    exchange = latest_tool_exchange(messages)
    if exchange is not None:
        return ". ".join(describe(e["name"], e["content"], e["is_error"]) for e in exchange) + "."
    text = last_user_text(messages)
    low = text.lower()
    available = {t["name"] for t in tools}
    phone = PHONE_RE.search(text)
    zip_m = ZIP_RE.search(PHONE_RE.sub("", text))
    calls = []
    if any(w in low for w in ("outage", "signal", "down", "internet", "slow")) and "check_outage" in available:
        if zip_m:
            calls.append(("check_outage", {"zip_code": zip_m.group()}))
        elif not phone:
            return "Which zip code are you in?"
    if any(w in low for w in ("bill", "charge", "owe", "late fee")) and phone and "get_bill" in available:
        calls.append(("get_bill", {"phone": phone.group()}))
    if any(w in low for w in ("sim", "fraud", "hacked", "stolen")) and phone and "check_sim_swap" in available:
        calls.append(("check_sim_swap", {"phone": phone.group()}))
    if not calls and phone and "get_account" in available:
        calls.append(("get_account", {"phone": phone.group()}))
    return calls or "I can help with outages, bills, credits and SIM security. What do you need?"


def banner(title: str) -> None:
    print("\n" + "=" * 78 + f"\n{title}\n" + "=" * 78)


def reset_backend() -> None:
    CREDIT_LEDGER.clear()
