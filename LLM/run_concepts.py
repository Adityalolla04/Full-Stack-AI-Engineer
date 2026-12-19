import os
import subprocess
import sys
from pathlib import Path


LLM_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(LLM_DIR, "outputs")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"
    scripts = sorted(
        script
        for script in Path(LLM_DIR).glob("[0-9][0-9]-*/*.py")
        if 1 <= int(script.parent.name[:2]) <= 13
    )
    if len(scripts) != 13:
        raise RuntimeError(f"Expected 13 concept scripts, found {len(scripts)}.")

    results = []
    for script in scripts:
        output_path = os.path.join(OUTPUT_DIR, f"{script.parent.name}.txt")
        command = [sys.executable, str(script)]
        if script.parent.name.startswith("05-"):
            command.append("--offline")

        with open(output_path, "w", encoding="utf-8") as output:
            output.write(f"Command: {' '.join(command)}\n\n")
            try:
                result = subprocess.run(
                    command,
                    cwd=LLM_DIR,
                    env=environment,
                    stdout=output,
                    stderr=subprocess.STDOUT,
                    text=True,
                    check=False,
                )
            except OSError as error:
                output.write(f"\n[runner] Could not start script: {error}\n")
                results.append((script.parent.name, output_path, "launch error"))
                continue

            status = "success" if result.returncode == 0 else f"failed ({result.returncode})"
            output.write(f"\n\n[runner] Exit status: {status}\n")
            results.append((script.parent.name, output_path, status))

    summary_path = os.path.join(OUTPUT_DIR, "run_summary.txt")
    with open(summary_path, "w", encoding="utf-8") as summary:
        for concept, output_path, status in results:
            summary.write(f"{concept}: {status} -> {os.path.basename(output_path)}\n")

    for concept, _, status in results:
        print(f"{concept}: {status}")
    print(f"Output directory: {OUTPUT_DIR}")

    if any(status != "success" for _, _, status in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
