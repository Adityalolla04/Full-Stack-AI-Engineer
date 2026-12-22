"""Load and validate customer packs.

A customer pack is a folder: config.yaml + policies/*.md + evals.jsonl.
Everything that differs between customers lives there, never in Python code.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

CUSTOMERS_DIR = Path(__file__).resolve().parents[1] / "customers"
VALID_ID = re.compile(r"[a-z0-9][a-z0-9-]*")


class Team(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    keywords: list[str] = Field(min_length=1)


class Config(BaseModel):
    # extra="forbid" turns a typo in config.yaml into a startup error.
    model_config = ConfigDict(extra="forbid")
    name: str
    industry: str
    greeting: str
    sign_off: str
    teams: list[Team] = Field(min_length=1)
    default_team: str
    urgent_team: str
    urgent_phrases: list[str] = Field(min_length=1)
    urgent_reply: str
    people_only_phrases: list[str] = []  # topics that must never get a draft
    synonyms: dict[str, str] = {}
    min_match: float = Field(default=0.3, gt=0, le=1)  # raise it to abstain more often
    samples: list[str] = []

    @model_validator(mode="after")
    def teams_exist(self) -> "Config":
        names = {team.name for team in self.teams}
        for field in ("default_team", "urgent_team"):
            if getattr(self, field) not in names:
                raise ValueError(f"{field} must be one of {sorted(names)}")
        return self


@dataclass(frozen=True)
class Section:
    """One '## heading' of a policy file: the unit we search and cite."""
    id: str
    title: str
    text: str


@dataclass(frozen=True)
class Customer:
    id: str
    config: Config
    sections: list[Section]


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def read_sections(path: Path) -> list[Section]:
    parts = re.split(r"^## +(.+)$", path.read_text(encoding="utf-8"), flags=re.M)
    # parts = [intro, heading1, body1, heading2, body2, ...]
    return [
        Section(f"{path.stem}#{slug(title)}", title.strip(), " ".join(body.split()))
        for title, body in zip(parts[1::2], parts[2::2])
        if body.strip()
    ]


def load_customer(customer_id: str, root: Path = CUSTOMERS_DIR) -> Customer:
    if not VALID_ID.fullmatch(customer_id):
        raise ValueError(f"Invalid customer id: {customer_id!r}")
    folder = root / customer_id
    raw = yaml.safe_load((folder / "config.yaml").read_text(encoding="utf-8"))
    sections = [s for f in sorted((folder / "policies").glob("*.md")) for s in read_sections(f)]
    if not sections:
        raise ValueError(f"{customer_id}: add at least one '## heading' with text in policies/")
    ids = [s.id for s in sections]
    if len(ids) != len(set(ids)):
        raise ValueError(f"{customer_id}: two policy sections share the same heading")
    return Customer(customer_id, Config.model_validate(raw), sections)


def load_all(root: Path = CUSTOMERS_DIR) -> dict[str, Customer]:
    chosen = [c.strip() for c in os.getenv("CUSTOMERS", "").split(",") if c.strip()]
    ids = chosen or sorted(p.parent.name for p in root.glob("*/config.yaml"))
    return {customer_id: load_customer(customer_id, root) for customer_id in ids}
