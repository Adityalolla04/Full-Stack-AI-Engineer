"""
agent_memory.py - How agents remember.

LLMs are stateless: every API call only knows what is in that request. "Memory"
is everything YOU do to decide what goes into the context window each turn.

This file builds the four memory types interviewers ask about:

  1. Short-term / working memory  - the current conversation, trimmed to fit a
                                    token budget, with older turns SUMMARISED.
  2. Long-term semantic memory    - durable facts about the user ("prefers SMS"),
                                    stored outside the prompt, RETRIEVED by
                                    similarity + recency + importance.
  3. Episodic memory              - records of past tasks and how they ended,
                                    so the agent can reuse what worked.
  4. Procedural memory            - learned rules / instructions that get added
                                    to the system prompt (e.g. "always confirm
                                    the zip code before checking outages").

Plus the WRITE path: extracting memories from a conversation (what to save,
when, and how to avoid duplicates/contradictions).

Run:  python LLM/20-agent-memory/agent_memory.py               (offline mock)
      USE_CLAUDE=1 python LLM/20-agent-memory/agent_memory.py  (real Claude)
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # the LLM folder (common.py)
from common import (TOOL_IMPLS, TOOLS, banner, describe, get_llm,  # noqa: E402
                    last_user_text, latest_tool_results, run_agent)


# ---------------------------------------------------------------------------
# Embeddings. Production: a real embedding model + a vector DB (pgvector,
# Pinecone, Qdrant, Chroma...). Here: a hashed bag-of-words so it runs anywhere.
# The retrieval LOGIC is identical; only the vector quality differs.
# ---------------------------------------------------------------------------

DIM = 256


def embed(text: str) -> list[float]:
    vec = [0.0] * DIM
    for tok in re.findall(r"[a-z0-9]+", text.lower()):
        h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
        vec[h % DIM] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def est_tokens(text: str) -> int:
    return max(1, len(text) // 4)  # rough rule of thumb; use count_tokens in production


# ---------------------------------------------------------------------------
# 1. Short-term memory: sliding window + running summary
# ---------------------------------------------------------------------------

class ShortTermMemory:
    """Keeps recent turns verbatim; folds older turns into a summary.

    Strategies you should be able to compare in an interview:
      * Full buffer            - simple, but grows until it overflows the window.
      * Sliding window (last N)- bounded, but forgets early facts abruptly.
      * Summary buffer (this)  - recent turns verbatim + LLM summary of the rest.
      * Token-budget trimming  - drop/summarise by tokens, not turn count.
      * Server-side compaction - the API summarises for you when near the limit.
    """

    def __init__(self, llm, max_tokens: int = 120, keep_last: int = 4):
        self.llm = llm
        self.max_tokens = max_tokens
        self.keep_last = keep_last
        self.turns: list[dict] = []
        self.summary = ""

    def add(self, role: str, text: str):
        self.turns.append({"role": role, "content": text})
        if sum(est_tokens(t["content"]) for t in self.turns) > self.max_tokens:
            self._compress()

    def _compress(self):
        old, self.turns = self.turns[:-self.keep_last], self.turns[-self.keep_last:]
        if not old:
            return
        transcript = "\n".join(f"{t['role']}: {t['content']}" for t in old)
        prompt = (f"Existing summary:\n{self.summary or '(none)'}\n\nNew lines:\n{transcript}\n\n"
                  "Update the summary. Keep names, numbers, decisions and open issues. Max 3 sentences.")
        self.summary = self.llm.chat("You summarise conversations.", [{"role": "user", "content": prompt}]).text
        print(f"   [short-term] compressed {len(old)} old turns into summary")

    def as_messages(self) -> list[dict]:
        msgs = list(self.turns)
        # The API needs the first message to be from the user.
        while msgs and msgs[0]["role"] != "user":
            msgs.pop(0)
        return msgs


# ---------------------------------------------------------------------------
# 2 + 3. Long-term store (semantic facts and episodes share one store)
# ---------------------------------------------------------------------------

@dataclass
class MemoryItem:
    text: str
    kind: str                    # "fact" | "episode" | "procedure"
    user_id: str
    importance: float = 0.5      # 0..1, set at write time
    created_at: float = field(default_factory=time.time)
    last_accessed: float = field(default_factory=time.time)
    vector: list[float] = field(default_factory=list)
    key: str | None = None       # facts with the same key overwrite each other


class LongTermMemory:
    """A persistent memory store with scored retrieval.

    score = w_sim * similarity + w_rec * recency + w_imp * importance
    (the formula from the "Generative Agents" paper, Park et al. 2023)

    Why not similarity alone? "What's my plan?" is similar to an old fact
    "plan: Basic" AND a new fact "plan: Unlimited". Recency breaks the tie;
    importance keeps rare-but-critical facts (fraud flags) from being buried.
    """

    def __init__(self, path: str = "memory_store.json"):
        self.path = Path(path)
        self.items: list[MemoryItem] = []
        if self.path.exists():
            self.items = [MemoryItem(**d) for d in json.loads(self.path.read_text())]

    def save(self):
        self.path.write_text(json.dumps([asdict(i) for i in self.items], indent=1))

    def write(self, text: str, kind: str, user_id: str, importance: float = 0.5, key: str | None = None):
        # Update-in-place for keyed facts: avoids storing contradictions like
        # "prefers SMS" and "prefers email" side by side.
        if key:
            for it in self.items:
                if it.user_id == user_id and it.key == key:
                    if it.text == text:
                        print(f"   [long-term] NO-OP {key}: already known")
                        return
                    print(f"   [long-term] UPDATE {key}: {it.text!r} -> {text!r}")
                    it.text, it.vector, it.created_at = text, embed(text), time.time()
                    self.save()
                    return
        # De-duplicate near-identical memories.
        v = embed(text)
        for it in self.items:
            if it.user_id == user_id and cosine(v, it.vector) > 0.95:
                print(f"   [long-term] SKIP near-duplicate {text!r}")
                return
        self.items.append(MemoryItem(text, kind, user_id, importance, vector=v, key=key))
        print(f"   [long-term] WRITE ({kind}, imp={importance}) {text!r}")
        self.save()

    def search(self, query: str, user_id: str, k: int = 3, kinds: tuple = ("fact", "episode", "procedure"),
               w_sim: float = 1.0, w_rec: float = 0.3, w_imp: float = 0.5, half_life_s: float = 3600 * 24 * 7):
        q = embed(query)
        now = time.time()
        scored = []
        for it in self.items:
            if it.user_id != user_id or it.kind not in kinds:   # tenant isolation!
                continue
            sim = cosine(q, it.vector)
            recency = 0.5 ** ((now - it.last_accessed) / half_life_s)
            scored.append((w_sim * sim + w_rec * recency + w_imp * it.importance, it))
        scored.sort(key=lambda x: x[0], reverse=True)
        top = [it for s, it in scored[:k] if s > 0.35]
        for it in top:
            it.last_accessed = now
        return top

    def explain(self, query: str, user_id: str, now: float | None = None,
                w_sim: float = 1.0, w_rec: float = 0.3, w_imp: float = 0.5, half_life_s: float = 3600 * 24 * 7):
        """Print the score breakdown so you can see WHY an item ranks first."""
        q, now = embed(query), now or time.time()
        rows = []
        for it in self.items:
            if it.user_id != user_id:
                continue
            sim = cosine(q, it.vector)
            rec = 0.5 ** ((now - it.last_accessed) / half_life_s)
            rows.append((w_sim * sim + w_rec * rec + w_imp * it.importance, sim, rec, it))
        print(f"   query: {query!r}")
        print(f"   {'score':>6} {'sim':>5} {'recency':>7} {'imp':>4}  memory")
        for total, sim, rec, it in sorted(rows, key=lambda r: r[0], reverse=True):
            print(f"   {total:6.2f} {sim:5.2f} {rec:7.2f} {it.importance:4.1f}  [{it.kind}] {it.text}")


# ---------------------------------------------------------------------------
# Memory extraction: the WRITE path
# ---------------------------------------------------------------------------

EXTRACT_PROMPT = """Extract durable facts about the user from this message that would help in
FUTURE conversations (identity, preferences, account details, ongoing issues).
Ignore small talk and one-off questions. Return JSON: [{"key": "...", "text": "...", "importance": 0-1}]
Message: """


def extract_memories(llm, user_text: str) -> list[dict]:
    """In production this is an LLM call (often a cheaper model, often async/
    background so it does not add latency). The mock below uses regexes."""
    resp = llm.chat("You extract memories. Reply with JSON only.",
                    [{"role": "user", "content": EXTRACT_PROMPT + user_text}])
    try:
        return json.loads(resp.text)
    except json.JSONDecodeError:
        return []


def mock_extractor_policy(system, messages, tools):
    """Pretend-LLM for extraction + summarisation + answering."""
    text = last_user_text(messages)
    if system.startswith("You extract memories"):
        msg = text.split("Message: ", 1)[-1]
        facts = []
        if m := re.search(r"my name is (\w+)", msg, re.I):
            facts.append({"key": "name", "text": f"User's name is {m.group(1)}", "importance": 0.6})
        if m := re.search(r"(555-\d{4})", msg):
            facts.append({"key": "phone", "text": f"User's phone number is {m.group(1)}", "importance": 0.8})
        if m := re.search(r"prefer (\w+)", msg, re.I):
            facts.append({"key": "contact_pref", "text": f"User prefers {m.group(1)} updates", "importance": 0.5})
        if m := re.search(r"live in (\d{5})|zip (?:is )?(\d{5})", msg, re.I):
            facts.append({"key": "zip", "text": f"User lives in zip {m.group(1) or m.group(2)}", "importance": 0.7})
        return json.dumps(facts)
    if system.startswith("You summarise"):
        new_lines = text.split("New lines:")[-1]
        user_lines = re.findall(r"user: (.+)", new_lines)
        prev = re.search(r"Existing summary:\n(.+?)\n\nNew lines", text, re.S)
        prev_n = int(m.group(1)) if prev and (m := re.search(r"asked (\d+)", prev.group(1))) else 0
        topics = sorted({w for line in user_lines for w in re.findall(r"data plan|roaming|Canada|outage|bill", line)})
        return (f"The user has asked {prev_n + len(user_lines)} questions so far about {', '.join(topics) or 'misc'}; "
                "the agent acknowledged each one. No open actions.")
    # Answering: use retrieved memory that the agent put into the system prompt.
    results = latest_tool_results(messages)
    if results is not None:
        pref = re.search(r"prefers (\w+) updates", system)
        follow = f" I'll send progress updates by {pref.group(1)}." if pref else ""
        return describe("check_outage", results[0]) + "." + follow
    if re.search(r"\bthanks?\b", text, re.I):
        name = re.search(r"name is (\w+)", system)
        return f"You're welcome{', ' + name.group(1) if name else ''}!"
    if "outage" in text.lower():
        zip_m = re.search(r"zip (\d{5})", system)
        if zip_m:  # memory supplied the zip code the user never typed this session
            return [("check_outage", {"zip_code": zip_m.group(1)})]
        return "Which zip code are you in?"
    name = re.search(r"name is (\w+)", system)
    return f"Got it{', ' + name.group(1) if name else ''}. How can I help?"


# ---------------------------------------------------------------------------
# The agent: assemble context from all memory types on every turn
# ---------------------------------------------------------------------------

BASE_SYSTEM = "You are a telecom support agent. Be concise."


class MemoryAgent:
    def __init__(self, llm, ltm: LongTermMemory, user_id: str):
        self.llm = llm
        self.ltm = ltm
        self.user_id = user_id
        self.stm = ShortTermMemory(llm)

    def build_system(self, query: str) -> str:
        facts = self.ltm.search(query + " name phone zip prefers", self.user_id, kinds=("fact",), k=4)
        episodes = self.ltm.search(query, self.user_id, kinds=("episode",), k=2)
        procedures = self.ltm.search(query, self.user_id, kinds=("procedure",), k=2)
        parts = [BASE_SYSTEM]
        if procedures:
            parts.append("Rules learned from past work:\n" + "\n".join(f"- {p.text}" for p in procedures))
        if facts:
            parts.append("What you know about this user:\n" + "\n".join(f"- {f.text}" for f in facts))
        if episodes:
            parts.append("Relevant past interactions:\n" + "\n".join(f"- {e.text}" for e in episodes))
        if self.stm.summary:
            parts.append("Earlier in this conversation: " + self.stm.summary)
        return "\n\n".join(parts)

    def chat(self, user_text: str) -> str:
        # WRITE: extract durable facts (often done async after responding).
        for f in extract_memories(self.llm, user_text):
            self.ltm.write(f["text"], "fact", self.user_id, f.get("importance", 0.5), key=f.get("key"))

        self.stm.add("user", user_text)
        system = self.build_system(user_text)   # READ: retrieve before calling the model
        messages = self.stm.as_messages()
        result = run_agent(self.llm, system, messages, [TOOLS["check_outage"]], TOOL_IMPLS)
        self.stm.add("assistant", result.output)

        if result.tool_calls:  # EPISODIC write: what we did and how it went
            self.ltm.write(f"Checked {result.tool_calls[0]['name']} {result.tool_calls[0]['input']}: "
                           f"{result.output[:80]}", "episode", self.user_id, 0.4)
        return result.output


def main():
    # A temp file stands in for a database so the demo leaves nothing behind.
    store_path = Path(tempfile.gettempdir()) / "agent_memory_demo_store.json"
    store_path.unlink(missing_ok=True)
    llm = get_llm(mock_extractor_policy)
    ltm = LongTermMemory(str(store_path))
    ltm.write("Always confirm which zip code an outage question is about.", "procedure", "u1", 0.9)

    banner("Session 1: the user tells us things")
    a1 = MemoryAgent(llm, ltm, "u1")
    for msg in ["Hi, my name is Priya and my number is 555-0142.",
                "I live in 75001 and I prefer SMS over email.",
                "Thanks, that's all for now."]:
        print(f"user> {msg}\nagent> {a1.chat(msg)}")

    banner("Session 2: brand new conversation (short-term memory is empty)")
    a2 = MemoryAgent(llm, LongTermMemory(str(store_path)), "u1")  # reload from disk
    q = "Is there an outage? My phone has no signal."
    print("System prompt assembled from long-term memory:\n" + "-" * 40)
    print(a2.build_system(q))
    print("-" * 40)
    print(f"user> {q}\nagent> {a2.chat(q)}")

    banner("Session 3: preference changes -> keyed UPDATE, not a contradiction")
    a3 = MemoryAgent(llm, LongTermMemory(str(store_path)), "u1")
    for msg in ["Actually I prefer email now.", "By the way, my name is Priya."]:
        print(f"user> {msg}\nagent> {a3.chat(msg)}")
    # An un-keyed write of the same fact (e.g. from a second extractor) is de-duplicated
    # by embedding similarity instead of piling up copies.
    a3.ltm.write("User's phone number is 555-0142", "fact", "u1", 0.8)

    banner("Why ranking uses similarity + recency + importance (Generative Agents)")
    demo = LongTermMemory(str(store_path))
    week = 3600 * 24 * 7
    for it in demo.items:            # pretend the procedure was last used 3 weeks ago
        if it.kind == "procedure":
            it.last_accessed -= 3 * week
    demo.explain("how should I contact the user about the outage", "u1")

    banner("Tenant isolation: another user cannot see u1's memories")
    print(LongTermMemory(str(store_path)).search("phone number name", "u2") or "(nothing for u2)")

    banner("Short-term compression in a long chat")
    a4 = MemoryAgent(llm, LongTermMemory(str(store_path)), "u1")
    for i in range(6):
        a4.chat(f"Question number {i} about my data plan and roaming charges in Canada.")
    print("Running summary:", a4.stm.summary)
    print("Verbatim turns kept:", len(a4.stm.turns))
    store_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
