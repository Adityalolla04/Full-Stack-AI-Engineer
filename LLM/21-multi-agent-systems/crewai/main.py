"""main.py - kick off the CrewAI version of the telecom multi-agent system.

Run (inside this folder's venv):
    .venv\\Scripts\\python main.py                 # offline mock LLM, no key needed
    set ANTHROPIC_API_KEY=... & .venv\\Scripts\\python main.py   # real Claude
    .venv\\Scripts\\python main.py --verbose       # CrewAI's own step-by-step logs
"""

from __future__ import annotations

import os
import sys

os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")  # no cloud trace prompts
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("OTEL_SDK_DISABLED", "true")

import mock_llm  # noqa: E402
import tools  # noqa: E402
from crew import TelecomSupportCrew  # noqa: E402
from tasks import CaseReport  # noqa: E402

INPUTS = {
    "customer_phone": "555-0142",
    "zip_code": "75001",
    "complaint": "No service since this morning, and I got a text that my SIM was changed.",
}


def show(title: str, result) -> None:
    print("\n" + "=" * 78 + f"\n{title}\n" + "=" * 78)
    print("Real tool executions:", *[f"  {t}" for t in tools.TOOL_LOG], sep="\n")
    if mock_llm.DELEGATIONS:
        print("Manager delegations:", *[f"  {d}" for d in mock_llm.DELEGATIONS], sep="\n")
    tools.TOOL_LOG.clear()
    mock_llm.DELEGATIONS.clear()
    for out in result.tasks_output:
        print(f"\n--- task owned by: {out.agent}\n{out.raw}")
    report = result.pydantic
    print("\nFinal structured output (Task.output_pydantic = CaseReport):")
    if isinstance(report, CaseReport):
        print(report.model_dump_json(indent=2))
    else:
        print(result.raw)
    usage = result.token_usage
    print(f"\nToken usage reported by CrewAI: total={usage.total_tokens} "
          f"prompt={usage.prompt_tokens} completion={usage.completion_tokens} "
          f"requests={usage.successful_requests} (estimated by the offline mock)")


def main() -> None:
    verbose = "--verbose" in sys.argv
    mode = "real Claude (anthropic/claude-opus-5-5)" if os.environ.get("ANTHROPIC_API_KEY") \
        else "offline mock (subclass of crewai BaseLLM)"
    print(f"LLM mode: {mode}")
    print(f"Inputs: {INPUTS}")

    crew_project = TelecomSupportCrew(verbose=verbose)
    seq = crew_project.crew()
    print("\nAgents:", [a.role for a in seq.agents])
    print("Tasks :", [t.name or t.description.split('.')[0][:50] for t in seq.tasks])
    show("1) Process.sequential - each task runs on its own agent, outputs flow via context",
         seq.kickoff(inputs=INPUTS))

    # A second customer where the SIM swap is NOT explained by an outage.
    other = {"customer_phone": "555-0177", "zip_code": "94105",
             "complaint": "My phone suddenly says SIM not provisioned."}
    show("2) Same crew, different inputs (no outage -> SIM swap is high risk)",
         TelecomSupportCrew(verbose=verbose).crew().kickoff(inputs=other))

    show("3) Process.hierarchical - a manager LLM delegates each task to a coworker",
         TelecomSupportCrew(verbose=verbose).hierarchical_crew().kickoff(inputs=INPUTS))


if __name__ == "__main__":
    main()
