"""A small ReAct loop for checking a delayed online order.

This runnable lesson uses a deterministic local model and sample data, so it
does not need an API key or contact a real order system.
"""

import json
import re
import sys
from dataclasses import dataclass
from typing import Any, Callable, List, Mapping, Optional, Protocol, Sequence


DEFAULT_REQUEST = "Where is my order ORD-1042, and when should it arrive?"
ORDER_ID_PATTERN = re.compile(r"\bORD-\d+\b", re.IGNORECASE)

DEMO_ORDERS = {
    "ORD-1042": {
        "status": "shipped",
        "tracking_number": "TRACK-7781",
        "item": "wireless headphones",
    }
}

DEMO_CARRIER_UPDATES = {
    "TRACK-7781": {
        "status": "Weather delay",
        "last_location": "Denver, CO",
        "estimated_delivery": "December 22, 2026",
    }
}


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: Mapping[str, Any]


@dataclass(frozen=True)
class Observation:
    tool_name: str
    result: Mapping[str, Any]


@dataclass(frozen=True)
class AgentDecision:
    summary: str
    tool_call: Optional[ToolCall] = None
    final_answer: Optional[str] = None

    def __post_init__(self) -> None:
        if (self.tool_call is None) == (self.final_answer is None):
            raise ValueError("A decision must contain exactly one tool call or final answer.")


class ReActModel(Protocol):
    def next_decision(
        self, user_request: str, observations: Sequence[Observation]
    ) -> AgentDecision:
        ...


class DemoModel:
    """Deterministic stand-in for an LLM; it chooses the next step from observations."""

    def next_decision(
        self, user_request: str, observations: Sequence[Observation]
    ) -> AgentDecision:
        order_match = ORDER_ID_PATTERN.search(user_request)
        if order_match is None:
            return AgentDecision(
                summary="I need an order ID to look up the shipment.",
                final_answer="Please share your order ID (for example, ORD-1042).",
            )

        order_id = order_match.group(0).upper()
        order_observation = _find_observation(observations, "lookup_order")
        if order_observation is None:
            return AgentDecision(
                summary="I need the order record before I can check its delivery.",
                tool_call=ToolCall("lookup_order", {"order_id": order_id}),
            )

        order = order_observation.result
        if order.get("error"):
            return AgentDecision(
                summary="The order lookup did not find a matching record.",
                final_answer=f"I couldn't find order {order_id}. Please check the ID.",
            )

        status = str(order.get("status", "unknown"))
        if status.lower() == "delivered":
            return AgentDecision(
                summary="The order record says this package was delivered.",
                final_answer=f"Order {order_id} is marked as delivered.",
            )
        if status.lower() not in {"shipped", "in_transit"}:
            return AgentDecision(
                summary="The order has no active shipment to track yet.",
                final_answer=f"Order {order_id} is currently {status}.",
            )

        tracking_number = order.get("tracking_number")
        if not isinstance(tracking_number, str) or not tracking_number:
            return AgentDecision(
                summary="The order record does not include a tracking number.",
                final_answer=f"Order {order_id} has shipped, but tracking is not available yet.",
            )

        carrier_observation = _find_observation(observations, "get_carrier_update")
        if carrier_observation is None:
            return AgentDecision(
                summary="The order is shipped, so I will check the carrier's latest update.",
                tool_call=ToolCall(
                    "get_carrier_update", {"tracking_number": tracking_number}
                ),
            )

        carrier_update = carrier_observation.result
        if carrier_update.get("error"):
            return AgentDecision(
                summary="The carrier could not provide a current scan.",
                final_answer=(
                    f"Order {order_id} has shipped, but I couldn't retrieve the "
                    "latest carrier update."
                ),
            )

        return AgentDecision(
            summary="I have both the order record and the latest carrier scan.",
            final_answer=(
                f"The latest carrier update for your "
                f"{order.get('item', 'item')} (order {order_id}) is "
                f"'{carrier_update.get('status', 'in transit')}' near "
                f"{carrier_update.get('last_location', 'an unknown location')}. "
                f"The current estimated delivery is "
                f"{carrier_update.get('estimated_delivery', 'not available')}."
            ),
        )


def _find_observation(
    observations: Sequence[Observation], tool_name: str
) -> Optional[Observation]:
    for observation in observations:
        if observation.tool_name == tool_name:
            return observation
    return None


def lookup_order(order_id: str) -> Mapping[str, Any]:
    """Look up an order in the local demo data."""
    order = DEMO_ORDERS.get(order_id.upper())
    if order is None:
        return {"error": f"No demo order found for {order_id}."}
    return dict(order)


def get_carrier_update(tracking_number: str) -> Mapping[str, Any]:
    """Return a carrier scan from the local demo data."""
    update = DEMO_CARRIER_UPDATES.get(tracking_number)
    if update is None:
        return {"error": f"No demo shipment found for {tracking_number}."}
    return dict(update)


Tool = Callable[..., Mapping[str, Any]]
TOOLS: Mapping[str, Tool] = {
    "lookup_order": lookup_order,
    "get_carrier_update": get_carrier_update,
}


def run_react_agent(
    user_request: str,
    model: ReActModel,
    tools: Mapping[str, Tool],
    max_steps: int = 5,
) -> str:
    """Run Thought/Action/Observation turns until the model returns a final answer."""
    if max_steps < 1:
        raise ValueError("max_steps must be at least 1.")

    observations: List[Observation] = []
    for step_number in range(1, max_steps + 1):
        decision = model.next_decision(user_request, observations)
        if decision.final_answer is not None:
            print(f"\nFinal answer: {decision.final_answer}")
            return decision.final_answer

        tool_call = decision.tool_call
        if tool_call is None:
            raise RuntimeError("The model returned neither a tool call nor an answer.")

        tool = tools.get(tool_call.name)
        if tool is None:
            raise ValueError(f"Tool is not registered: {tool_call.name}")

        print(f"\nStep {step_number} decision: {decision.summary}")
        print(
            f"Action: {tool_call.name}("
            f"{json.dumps(dict(tool_call.arguments), sort_keys=True)})"
        )
        result = tool(**tool_call.arguments)
        print(f"Observation: {json.dumps(dict(result), sort_keys=True)}")
        observations.append(Observation(tool_call.name, result))

    raise RuntimeError(f"Agent did not finish within {max_steps} steps.")


def main(argv: Optional[Sequence[str]] = None) -> None:
    request_parts = list(sys.argv[1:] if argv is None else argv)
    user_request = " ".join(request_parts) if request_parts else DEFAULT_REQUEST

    print("ReAct order-support demo (local sample data; no live system is contacted).")
    print(f"User: {user_request}")
    run_react_agent(user_request, DemoModel(), TOOLS)


if __name__ == "__main__":
    main()
