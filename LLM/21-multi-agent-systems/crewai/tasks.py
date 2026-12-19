"""tasks.py - the Tasks (WHAT) and the structured final output.

A Task = description + expected_output + the agent that owns it, plus:
  context          - list of earlier Tasks whose outputs are injected as input
                     (this is how information flows between agents)
  output_pydantic  - parse the final answer into a pydantic model (validated JSON)
  output_json / output_file / guardrail / async_execution / human_input - more knobs
"""

from __future__ import annotations

from typing import Literal

from crewai import Agent, Task
from pydantic import BaseModel, Field


class CaseReport(BaseModel):
    """The contract for the crew's final answer. Downstream code can trust its shape."""
    customer_phone: str
    outage_confirmed: bool
    outage_eta_hours: int | None = None
    fraud_risk: Literal["low", "medium", "high"]
    recommended_credit_usd: float = Field(ge=0, le=100)
    next_actions: list[str]
    customer_sms: str = Field(max_length=320)


def network_task(config: dict, agent: Agent) -> Task:
    return Task(config=config, agent=agent)


def billing_task(config: dict, agent: Agent, network: Task) -> Task:
    return Task(config=config, agent=agent, context=[network])


def fraud_task(config: dict, agent: Agent, network: Task) -> Task:
    # Fraud needs the outage facts: a SIM swap inside an outage zone is lower risk.
    return Task(config=config, agent=agent, context=[network])


def report_task(config: dict, agent: Agent, network: Task, billing: Task, fraud: Task) -> Task:
    return Task(config=config, agent=agent, context=[network, billing, fraud],
                output_pydantic=CaseReport)


def unassigned_tasks(tasks_config: dict) -> list[Task]:
    """The same four tasks with no `agent`, for Process.hierarchical."""
    cfg = {name: {k: v for k, v in c.items() if k not in ("agent", "context")}
           for name, c in tasks_config.items()}
    network = Task(config=cfg["network_task"])
    billing = Task(config=cfg["billing_task"], context=[network])
    fraud = Task(config=cfg["fraud_task"], context=[network])
    report = Task(config=cfg["report_task"], context=[network, billing, fraud],
                  output_pydantic=CaseReport)
    return [network, billing, fraud, report]
