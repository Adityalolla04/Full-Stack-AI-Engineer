"""agents.py - the Agents (WHO). One factory per agent.

An Agent = role + goal + backstory (its persona/system prompt) + tools + an LLM
+ behaviour flags. The YAML in config/agents.yaml holds the text; this file adds
the parts that are code: tools, llm, delegation, iteration limits.

Key Agent parameters you should know for interviews:
  role / goal / backstory  - prompt ingredients; role is also its "address"
  tools                    - what it may call (least privilege: only what it needs)
  llm                      - model for this agent (can differ per agent: cheap vs smart)
  allow_delegation         - may it hand work to / ask questions of other agents?
  max_iter                 - cap on think->act->observe loops (runaway protection)
  verbose                  - print the agent's reasoning trace
  memory / reasoning / max_rpm / max_execution_time - further production knobs
"""

from __future__ import annotations

from crewai import Agent

from tools import (check_outage_tool, check_sim_swap_tool, get_account_tool, get_bill_tool,
                   issue_credit_tool)


def network_specialist(config: dict, llm, verbose: bool = True) -> Agent:
    return Agent(config=config, tools=[check_outage_tool], llm=llm,
                 allow_delegation=False, max_iter=4, verbose=verbose)


def billing_specialist(config: dict, llm, verbose: bool = True) -> Agent:
    # Gets the money-moving tool, but the tool itself enforces the approval limit.
    return Agent(config=config, tools=[get_bill_tool, issue_credit_tool], llm=llm,
                 allow_delegation=False, max_iter=4, verbose=verbose)


def fraud_analyst(config: dict, llm, verbose: bool = True) -> Agent:
    return Agent(config=config, tools=[check_sim_swap_tool, get_account_tool], llm=llm,
                 allow_delegation=False, max_iter=4, verbose=verbose)


def support_lead(config: dict, llm, verbose: bool = True) -> Agent:
    # No tools: it only reasons over the other agents' outputs (task context).
    # allow_delegation=True lets it ask a specialist a follow-up question.
    return Agent(config=config, tools=[], llm=llm,
                 allow_delegation=True, max_iter=3, verbose=verbose)
