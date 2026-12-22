"""Turn one incoming request into a routed, cited draft for a human to review.

redact -> check urgent -> choose team -> people-only topics -> search policies -> draft or abstain
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

from .customers import Customer, Section
from .drafting import Drafter

# Order matters: long card numbers must be caught before phone numbers.
PRIVATE = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("CARD", re.compile(r"(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)")),
    ("SSN", re.compile(r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)")),
    ("PHONE", re.compile(r"(?<!\d)(?:\+?1[ .-]?)?\(?\d{3}\)?[ .-]?\d{3}[ .-]?\d{4}(?!\d)")),
]
STOPWORDS = set(
    "a about am an and any are as at be been but by can could did do does for from get had has have "
    "hello help hi how i if in is it its just me my need of on or our please so thank thanks that the "
    "their them there they this to us want was we were what when where which who will with would you your"
    .split()
)


def redact(text: str) -> str:
    """Remove common private numbers. This does NOT catch names or addresses."""
    for label, pattern in PRIVATE:
        text = pattern.sub(f"[{label}]", text)
    return text


def stem(word: str) -> str:
    """Tiny suffix stripper so 'refunds' and 'refunded' both match 'refund'."""
    for suffix in ("ing", "ies", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[: -len(suffix)] + ("y" if suffix == "ies" else "")
            if suffix in ("ing", "ed") and word[-1] == word[-2] and word[-1] not in "lsz":
                word = word[:-1]  # stopped -> stop
            break
    if word.endswith("ll") and len(word) > 5:
        word = word[:-1]  # cancelling -> cancel
    return word[:-1] if word.endswith("e") and len(word) > 3 else word


def tokens(text: str, synonyms: dict[str, str] | None = None) -> list[str]:
    words = re.findall(r"[a-z0-9]+", text.lower().replace("'", ""))
    if synonyms:
        words = [w for word in words for w in synonyms.get(word, word).lower().split()]
    return [stem(w) for w in words if w not in STOPWORDS]


def contains_phrase(text: str, phrase: str) -> bool:
    def flat(value: str) -> str:
        return " ".join(re.findall(r"[a-z0-9]+", value.lower().replace("'", "")))
    return f" {flat(phrase)} " in f" {flat(text)} "


def first_match(phrases: list[str], text: str) -> str | None:
    return next((p for p in phrases if contains_phrase(text, p)), None)


def choose_team(customer: Customer, text: str) -> str:
    """The team with the most matching keywords wins; no match goes to the default."""
    words = set(tokens(text, customer.config.synonyms))
    scores = [
        (sum(set(tokens(k)) <= words for k in team.keywords), team.name)
        for team in customer.config.teams
    ]
    best_score, best_team = max(scores, key=lambda item: item[0])
    return best_team if best_score else customer.config.default_team


@dataclass(frozen=True)
class Match:
    section: Section
    score: float     # BM25, used to rank
    coverage: float  # 0-1, share of the question's known words found in this section


class PolicySearch:
    """BM25 keyword search. A few dozen sections do not need a vector database."""

    def __init__(self, customer: Customer):
        self.synonyms = customer.config.synonyms
        self.sections = customer.sections
        # The title counts twice because it names what the section is about.
        self.docs = [Counter(tokens(f"{s.title} {s.title} {s.text}", self.synonyms)) for s in self.sections]
        self.titles = [set(tokens(s.title, self.synonyms)) for s in self.sections]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.average = sum(self.lengths) / len(self.lengths)

    def idf(self, word: str) -> float:
        found = sum(word in d for d in self.docs)
        return math.log(1 + (len(self.docs) - found + 0.5) / (found + 0.5))

    def search(self, question: str, limit: int = 3) -> list[Match]:
        words = set(tokens(question, self.synonyms))
        weight = {w: self.idf(w) for w in words}
        # Words no policy uses ("Tuesday", "neighbour") say nothing about which policy fits.
        total = sum(weight[w] for w in words if any(w in d for d in self.docs)) or 1.0
        matches = []
        for section, doc, title, length in zip(self.sections, self.docs, self.titles, self.lengths):
            # Sharing a word with the heading means the question is about this topic.
            # Sharing only body words ("send", "days") is usually a coincidence.
            if not words & title:
                continue
            hits = [w for w in words if w in doc]
            score = sum(
                weight[w] * doc[w] * 2.5 / (doc[w] + 1.5 * (0.25 + 0.75 * length / self.average))
                for w in hits
            )
            matches.append(Match(section, score, sum(weight[w] for w in hits) / total))
        return sorted(matches, key=lambda m: (-m.score, m.section.id))[:limit]


@dataclass(frozen=True)
class Result:
    text: str            # redacted request
    team: str
    urgent: bool
    outcome: str         # urgent | drafted | needs_human
    reason: str
    draft: str
    sources: list[str]
    drafter: str


def process(customer: Customer, search: PolicySearch, drafter: Drafter, raw_text: str) -> Result:
    text = redact(raw_text)
    config = customer.config

    phrase = first_match(config.urgent_phrases, text)
    if phrase:
        # Urgent requests never get a generated answer, only the approved wording.
        return Result(text, config.urgent_team, True, "urgent",
                      f"Matched urgent phrase: {phrase}", config.urgent_reply, [], "fixed")

    team = choose_team(customer, text)
    phrase = first_match(config.people_only_phrases, text)
    if phrase:
        return Result(text, team, False, "needs_human",
                      f"This topic is always answered by a person: {phrase}", "", [], "none")

    matches = search.search(text)
    if not matches or matches[0].coverage < config.min_match:
        return Result(text, team, False, "needs_human",
                      "No policy section matched well enough to answer.", "", [], "none")

    draft = drafter.draft(customer, text, [m.section for m in matches])
    if draft is None:
        return Result(text, team, False, "needs_human",
                      "The policies found do not answer this request.", "", [], drafter.name)
    body = f"{config.greeting}\n\n{draft.answer}\n\n{config.sign_off}"
    return Result(text, team, False, "drafted", draft.note, body, draft.sources, draft.drafter)
