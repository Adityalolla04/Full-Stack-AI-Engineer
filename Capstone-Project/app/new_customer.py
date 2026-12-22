"""Create a starter customer pack.

    python -m app.new_customer corner-bakery --name "Corner Bakery" --industry "food service"
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

from .customers import CUSTOMERS_DIR, VALID_ID, load_customer

POLICY = """# Policies

Replace this with the customer's real wording. Each "## heading" becomes one citable source.

## Opening hours

We are open Monday to Friday, 9 am to 5 pm. Our office is closed on public holidays.
"""


def create(customer_id: str, name: str, industry: str, root: Path = CUSTOMERS_DIR) -> Path:
    if not VALID_ID.fullmatch(customer_id):
        raise ValueError("Use lowercase letters, numbers and dashes, for example corner-bakery")
    folder = root / customer_id
    (folder / "policies").mkdir(parents=True)  # fails if the pack already exists
    config = {
        "name": name, "industry": industry,
        "greeting": "Hello,", "sign_off": f"Kind regards,\n{name}",
        "teams": [{"name": "General", "keywords": ["hours", "open", "contact"]}],
        "default_team": "General", "urgent_team": "General",
        "urgent_phrases": ["emergency"],
        "urgent_reply": "If anyone is in danger, call your local emergency number now. "
                        "A member of our team has read your message and will follow up.",
        "people_only_phrases": [], "synonyms": {}, "min_match": 0.3, "samples": ["What are your opening hours?"],
    }
    (folder / "config.yaml").write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    (folder / "policies" / "policies.md").write_text(POLICY, encoding="utf-8")
    case = {"text": "What are your opening hours?", "team": "General", "outcome": "drafted",
            "source": "policies#opening-hours"}
    (folder / "evals.jsonl").write_text(json.dumps(case) + "\n", encoding="utf-8")
    load_customer(customer_id, root)
    return folder


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a starter customer pack")
    parser.add_argument("id")
    parser.add_argument("--name", required=True)
    parser.add_argument("--industry", required=True)
    args = parser.parse_args()
    try:
        folder = create(args.id, args.name, args.industry)
    except (ValueError, FileExistsError) as error:
        raise SystemExit(f"Could not create the pack: {error}") from error
    print(f"Created {folder}\nNext: edit config.yaml and policies/, then run: "
          f"python -m evals.run_evals --customer {args.id}")


if __name__ == "__main__":
    main()
