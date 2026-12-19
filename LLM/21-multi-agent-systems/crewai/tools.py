"""tools.py - CrewAI tools wrapping the shared telecom backend (LLM/common.py).

Two ways to define a CrewAI tool:
  1. @tool("name") on a plain function - name, description (docstring) and the
     argument schema (type hints) are generated for you. Quick and readable.
  2. Subclass BaseTool - explicit args_schema (pydantic), custom validation,
     state, caching. Use it for tools with side effects or business rules.

The agent sees each tool's name + description + argument schema and decides when
to call it, exactly like Anthropic tool use in the hand-written version.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from crewai.tools import BaseTool, tool
from pydantic import BaseModel, Field

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the LLM folder
import common  # noqa: E402


TOOL_LOG: list[str] = []  # every real tool execution, printed by main.py


def _call(fn, **kwargs) -> str:
    """Tools return strings to the agent. Errors are returned, not raised, so the
    agent can read them and recover (same idea as is_error tool results)."""
    TOOL_LOG.append(f"{fn.__name__}({kwargs})")
    try:
        return json.dumps(fn(**kwargs))
    except common.ToolError as e:
        return f"ERROR: {e}"


# ---- Option 1: @tool decorator ---------------------------------------------

@tool("check_outage")
def check_outage_tool(zip_code: str) -> str:
    """Check the network outage map for a 5-digit US zip code. Returns status, cause and ETA."""
    return _call(common.check_outage, zip_code=zip_code)


@tool("get_account")
def get_account_tool(phone: str) -> str:
    """Look up the customer's account (name, plan, zip, tenure) by phone number like 555-0142."""
    return _call(common.get_account, phone=phone)


@tool("get_bill")
def get_bill_tool(phone: str) -> str:
    """Get the customer's current bill: amount due, due date and line items."""
    return _call(common.get_bill, phone=phone)


@tool("check_sim_swap")
def check_sim_swap_tool(phone: str) -> str:
    """Check whether the SIM card for this phone number was swapped recently (fraud signal)."""
    return _call(common.check_sim_swap, phone=phone)


# ---- Option 2: BaseTool subclass with a business rule ------------------------

class IssueCreditInput(BaseModel):
    phone: str = Field(..., description="Customer phone number, e.g. 555-0142")
    amount: float = Field(..., description="Credit in USD")
    reason: str = Field(..., description="Why the credit is being applied")


class IssueCreditTool(BaseTool):
    name: str = "issue_credit"
    description: str = ("Apply a one-time bill credit in USD. Credits above the approval "
                        "limit are refused and must go to a human supervisor.")
    args_schema: type[BaseModel] = IssueCreditInput
    approval_limit_usd: float = 15.0

    def _run(self, phone: str, amount: float, reason: str) -> str:
        if amount > self.approval_limit_usd:
            return (f"REFUSED: {amount} USD exceeds the {self.approval_limit_usd} USD limit. "
                    "Escalate to a supervisor for approval.")
        return _call(common.issue_credit, phone=phone, amount=amount, reason=reason)


issue_credit_tool = IssueCreditTool()
