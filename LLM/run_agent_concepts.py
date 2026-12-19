"""Run the agent concepts (20-25) and save each console output to LLM/outputs/.

Same format as run_concepts.py: one text file per run, starting with the command
and ending with "[runner] Exit status", plus a summary file.

    python LLM/run_agent_concepts.py

After the runs, each output is pasted into its README between OUTPUT markers,
so re-running refreshes the notes.

The CrewAI demo runs with the venv in LLM/21-multi-agent-systems/crewai/.venv if
it exists (see that folder's README); otherwise it is reported as skipped.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

LLM_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = LLM_DIR / "outputs"
CREWAI_DIR = LLM_DIR / "21-multi-agent-systems" / "crewai"
CREWAI_PY = CREWAI_DIR / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

# (output name, python, script, args, working dir, expected exit code)
RUNS = [
    ("20-agent-memory", sys.executable, "20-agent-memory/agent_memory.py", [], LLM_DIR, 0),
    ("21-multi-agent-systems", sys.executable, "21-multi-agent-systems/multi_agent_systems.py", [], LLM_DIR, 0),
    ("21-multi-agent-systems-crewai", str(CREWAI_PY), "21-multi-agent-systems/crewai/main.py", [], CREWAI_DIR, 0),
    ("22-agent-orchestration", sys.executable, "22-agent-orchestration/agent_orchestration.py", [], LLM_DIR, 0),
    ("23-guardrails", sys.executable, "23-guardrails/guardrails.py", [], LLM_DIR, 0),
    ("24-evals-save", sys.executable, "24-evals/evals.py", ["--save"], LLM_DIR, 0),
    ("24-evals", sys.executable, "24-evals/evals.py", [], LLM_DIR, 0),
    # The buggy candidate MUST fail the regression gate (exit code 1).
    ("24-evals-buggy", sys.executable, "24-evals/evals.py", ["--buggy"], LLM_DIR, 1),
    ("25-observability-and-tracing", sys.executable,
     "25-observability-and-tracing/observability_and_tracing.py", [], LLM_DIR, 0),
]

README_FOR = {
    "20-agent-memory": "20-agent-memory/README.md",
    "21-multi-agent-systems": "21-multi-agent-systems/README.md",
    "21-multi-agent-systems-crewai": "21-multi-agent-systems/crewai/README.md",
    "22-agent-orchestration": "22-agent-orchestration/README.md",
    "23-guardrails": "23-guardrails/README.md",
    "24-evals-save": "24-evals/README.md",
    "24-evals": "24-evals/README.md",
    "24-evals-buggy": "24-evals/README.md",
    "25-observability-and-tracing": "25-observability-and-tracing/README.md",
}
FENCE = "`" * 3


def paste_outputs_into_readmes():
    """Put each saved output into its README between OUTPUT markers (idempotent)."""
    for name, readme in README_FOR.items():
        out_file, readme_path = OUTPUT_DIR / f"{name}.txt", LLM_DIR / readme
        if not out_file.exists() or not readme_path.exists():
            continue
        body = out_file.read_text(encoding="utf-8").rstrip().replace(FENCE, "'''")
        block = (f"<!-- OUTPUT:{name} -->\n<details open>\n<summary>outputs/{name}.txt</summary>\n\n"
                 f"{FENCE}text\n{body}\n{FENCE}\n\n</details>\n<!-- /OUTPUT:{name} -->")
        text = readme_path.read_text(encoding="utf-8")
        pattern = re.compile(rf"<!-- OUTPUT:{re.escape(name)} -->(?:.*?<!-- /OUTPUT:{re.escape(name)} -->)?",
                             re.S)
        readme_path.write_text(pattern.sub(lambda _: block, text, count=1), encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("USE_CLAUDE", None)          # saved outputs are always the offline, reproducible run
    env.pop("ANTHROPIC_API_KEY", None)   # so the CrewAI demo also uses its offline mock
    results = []
    for name, python, script, args, cwd, expected in RUNS:
        out_path = OUTPUT_DIR / f"{name}.txt"
        if not Path(python).exists():
            results.append((name, "skipped (crewai venv missing)"))
            continue
        command = [python, str(LLM_DIR / script), *args]
        shown = " ".join(["python", f"LLM/{script}", *args])
        with out_path.open("w", encoding="utf-8") as f:
            f.write(f"Command: {shown}\n\n")
            f.flush()
            rc = subprocess.run(command, cwd=cwd, env=env, stdout=f, stderr=subprocess.STDOUT,
                                text=True, check=False).returncode
            ok = rc == expected
            status = "success" if ok and rc == 0 else \
                f"success (exit {rc} expected: gate failed as designed)" if ok else f"failed ({rc})"
            f.write(f"\n\n[runner] Exit status: {status}\n")
        results.append((name, status))

    with (OUTPUT_DIR / "agent_run_summary.txt").open("w", encoding="utf-8") as s:
        for name, status in results:
            s.write(f"{name}: {status} -> {name}.txt\n")
    paste_outputs_into_readmes()
    for name, status in results:
        print(f"{name}: {status}")
    if any(st.startswith("failed") for _, st in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
