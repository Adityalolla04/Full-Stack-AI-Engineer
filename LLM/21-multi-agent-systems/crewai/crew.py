"""crew.py - the Crew (HOW the agents work together).

@CrewBase is CrewAI's project convention:
  * agents_config / tasks_config point at YAML files (loaded relative to this file)
  * @agent methods build Agents, @task methods build Tasks
  * @crew assembles them; self.agents / self.tasks are collected automatically
    in the order the decorated methods are defined.

Process.sequential  : tasks run in order, each owned by its own agent; the output
                      of a task flows to later tasks through `context`.
Process.hierarchical: a manager agent (built from manager_llm) owns every task
                      and delegates to the specialists with the built-in
                      "Delegate work to coworker" / "Ask question to coworker" tools.
"""

from __future__ import annotations

import os

from crewai import LLM, Crew, Process
from crewai.project import CrewBase, agent, crew, task

import agents as A
import tasks as T
from mock_llm import OfflineMockLLM


def make_llm():
    """Real Claude when an API key is present, otherwise the offline mock.

    CrewAI's LLM class takes "provider/model" strings; for Anthropic it uses the
    native Anthropic SDK (pip install "crewai[anthropic]").
    """
    if os.environ.get("ANTHROPIC_API_KEY"):
        return LLM(model="anthropic/claude-opus-5-5", temperature=0.2, max_tokens=2048)
    return OfflineMockLLM()


@CrewBase
class TelecomSupportCrew:
    """Outage + billing + fraud triage for one customer complaint."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self, verbose: bool = False):
        # One LLM object PER agent: lets you pick a model per role (cheap vs strong), and
        # CrewAI sums usage per agent, so a shared instance would be counted several times.
        self.verbose = verbose

    # ---- Agents (WHO) ------------------------------------------------------
    @agent
    def network_specialist(self):
        return A.network_specialist(self.agents_config["network_specialist"], make_llm(), self.verbose)

    @agent
    def billing_specialist(self):
        return A.billing_specialist(self.agents_config["billing_specialist"], make_llm(), self.verbose)

    @agent
    def fraud_analyst(self):
        return A.fraud_analyst(self.agents_config["fraud_analyst"], make_llm(), self.verbose)

    @agent
    def support_lead(self):
        return A.support_lead(self.agents_config["support_lead"], make_llm(), self.verbose)

    # ---- Tasks (WHAT) - @task results are cached, so the same Task object is
    # reused when it appears as `context` of a later task. -------------------
    @task
    def network_task(self):
        return T.network_task(self.tasks_config["network_task"], self.network_specialist())

    @task
    def billing_task(self):
        return T.billing_task(self.tasks_config["billing_task"], self.billing_specialist(),
                              self.network_task())

    @task
    def fraud_task(self):
        return T.fraud_task(self.tasks_config["fraud_task"], self.fraud_analyst(), self.network_task())

    @task
    def report_task(self):
        return T.report_task(self.tasks_config["report_task"], self.support_lead(),
                             self.network_task(), self.billing_task(), self.fraud_task())

    # ---- Crew (HOW) --------------------------------------------------------
    @crew
    def crew(self) -> Crew:
        return Crew(agents=self.agents, tasks=self.tasks, process=Process.sequential,
                    verbose=self.verbose)

    def hierarchical_crew(self) -> Crew:
        """Same agents and tasks, but a manager decides who does what.

        In hierarchical mode the manager owns every task, so the specialists are
        passed as `agents` (the manager's coworkers) and task.agent is ignored.
        """
        specialists = [self.network_specialist(), self.billing_specialist(),
                       self.fraud_analyst(), self.support_lead()]
        # Tasks WITHOUT an owner: the manager must choose a coworker for each one.
        # (If task.agent is set, CrewAI only lets the manager delegate to that agent.)
        tasks = T.unassigned_tasks(self.tasks_config)
        return Crew(agents=specialists, tasks=tasks, process=Process.hierarchical,
                    manager_llm=make_llm(), verbose=self.verbose)
