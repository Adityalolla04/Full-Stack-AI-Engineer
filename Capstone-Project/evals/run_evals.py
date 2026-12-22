"""Score each customer pack against its own labelled examples. Exits 1 below the gate.

    python -m evals.run_evals
    python -m evals.run_evals --customer sunrise-clinic

evals.jsonl          examples used while configuring the pack; gated
evals_holdout.jsonl  examples never used for tuning; reported, not gated.
                     This is the honest estimate. If you tune on it, write new ones.
"""

from __future__ import annotations

import argparse
import json

from app.customers import CUSTOMERS_DIR, load_all
from app.drafting import get_drafter
from app.pipeline import PolicySearch, process

# Missing an urgent request is the one mistake a rollout cannot accept.
GATES = {"urgent caught": 1.0, "false urgent avoided": 0.8, "right team": 0.8,
         "right source": 0.8, "abstained when it should": 0.8}


def score(customer, drafter, filename: str) -> tuple[dict[str, tuple[int, int]], list[str]]:
    search = PolicySearch(customer)
    checks: dict[str, list[bool]] = {name: [] for name in GATES}
    misses = []
    lines = (CUSTOMERS_DIR / customer.id / filename).read_text(encoding="utf-8").splitlines()
    for case in (json.loads(line) for line in lines if line.strip()):
        got = process(customer, search, drafter, case["text"])
        results = {"right team": got.team == case["team"]}
        if case["outcome"] == "urgent":
            results["urgent caught"] = got.urgent
        else:
            results["false urgent avoided"] = not got.urgent
        if case["outcome"] == "drafted":
            results["right source"] = case["source"] in got.sources
        if case["outcome"] == "needs_human":
            results["abstained when it should"] = got.outcome == "needs_human"
        for name, passed in results.items():
            checks[name].append(passed)
            if not passed:
                misses.append(f"{name}: {case['text']!r} -> {got.team} / {got.outcome} / {got.sources}")
    return {name: (sum(v), len(v)) for name, v in checks.items() if v}, misses


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--customer")
    args = parser.parse_args()
    customers, drafter = load_all(), get_drafter()
    if args.customer and args.customer not in customers:
        raise SystemExit(f"Unknown customer. Choose from: {', '.join(customers)}")
    failed = False
    for customer in customers.values():
        if args.customer and customer.id != args.customer:
            continue
        totals, misses = score(customer, drafter, "evals.jsonl")
        print(f"\n{customer.config.name} (drafter: {drafter.name})")
        for name, (passed, count) in totals.items():
            ok = passed / count >= GATES[name]
            failed |= not ok
            print(f"  {'PASS' if ok else 'FAIL'}  {name:<26} {passed}/{count}  (gate {GATES[name]:.0%})")
        for miss in misses:
            print(f"  miss  {miss}")
        if (CUSTOMERS_DIR / customer.id / "evals_holdout.jsonl").exists():
            totals, misses = score(customer, drafter, "evals_holdout.jsonl")
            print("  held-out: " + ", ".join(f"{name} {p}/{n}" for name, (p, n) in totals.items()))
            for miss in misses:
                print(f"    miss  {miss}")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
