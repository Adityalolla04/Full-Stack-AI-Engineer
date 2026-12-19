# 20. Agent Memory

An LLM call is **stateless**: the model only sees the context included in that request. What we call an agent's memory is the surrounding application's work: deciding what conversation history to keep, what to summarize, which facts to store outside the prompt, and what to retrieve for a later turn.

## Real-world example

Priya tells a telecom support bot her name, phone number, zip code (75001) and that she prefers SMS. A week later she opens a brand-new chat and types *"Is there an outage? My phone has no signal."* — no zip code. The agent retrieves her zip from long-term memory, calls `check_outage("75001")`, and answers *"…I'll send progress updates by SMS."* When she later says *"Actually I prefer email now"*, the old preference is **replaced**, not stored next to it.

## Run the example

```bash
python LLM/20-agent-memory/agent_memory.py               # offline, deterministic mock LLM
USE_CLAUDE=1 python LLM/20-agent-memory/agent_memory.py  # real Claude (needs ANTHROPIC_API_KEY)
```

Standard library only. Shared building blocks (fake telecom tools, `run_agent` loop, `MockLLM`/`ClaudeLLM`) live in [`../common.py`](../common.py).

## Four kinds of memory

| Type | Human analogy | What it stores | Where it lives | In the code |
|---|---|---|---|---|
| **Short-term / working** | what you hold in your head during a call | the current conversation | the prompt (messages) | `ShortTermMemory` – recent turns verbatim + running summary |
| **Long-term semantic** | facts you know about a friend | durable facts: name, plan, preferences | vector DB / KV store / graph | `LongTermMemory` with `kind="fact"` |
| **Episodic** | "last time I did X, Y happened" | past tasks and their outcomes | vector DB / logs | `kind="episode"` written after a tool call |
| **Procedural** | habits, skills, rules | learned instructions ("always confirm the zip") | system prompt / rules store | `kind="procedure"` injected as "Rules learned" |

### Short-term strategies

- **Full buffer** – send everything. Simple, but cost grows every turn and eventually overflows the window.
- **Sliding window (last N turns)** – bounded, but forgets early facts abruptly ("what was my order number?").
- **Summary buffer** (this file) – recent turns verbatim + an LLM-written summary of older turns. Keeps names, numbers, decisions.
- **Token-budget trimming** – trim by tokens, not turns (one pasted log can be 5k tokens).
- **Server-side compaction / context editing** – the platform summarises or clears old tool results for you near the limit.

### Long-term retrieval: the Generative Agents score

```
score = w_sim * cosine(query, memory) + w_rec * 0.5^(age / half_life) + w_imp * importance
```

From *Generative Agents* (Park et al., 2023). Similarity alone fails: *"what's my plan?"* matches both the old *"plan: Basic"* and the new *"plan: Unlimited"*. **Recency** breaks ties; **importance** stops rare-but-critical facts (a fraud flag) being buried by chit-chat. The demo prints the score breakdown so you can see a 3-week-old, high-importance procedure still ranking near the top.

### Writing memories

1. **Extract** – an LLM call (often a cheaper model, often async after replying) turns a message into candidate facts `{key, text, importance}`.
2. **Upsert by key** – `contact_pref` from "SMS" to "email" is an **UPDATE**, not a second contradictory fact. Same value again → **NO-OP**.
3. **Deduplicate** – unkeyed near-duplicates (cosine > 0.95) are skipped.
4. **Scope** – every item carries `user_id`; retrieval filters on it (**tenant isolation**).
5. **Forget** – TTLs, decay, user deletion requests (GDPR "right to be forgotten").

## Design trade-offs

- **What to remember**: everything (noisy, expensive, privacy risk) vs only extracted facts (can miss nuance). Most systems store raw transcripts cheaply and extract facts for retrieval.
- **When to write**: synchronously (consistent, adds latency) vs background job (fast replies, memory lags one turn).
- **Retrieval**: vector similarity (fuzzy, scales) vs keyed lookups (exact, needs a schema) vs knowledge graph (relationships, harder to build). Hybrid is common.
- **Where memory goes in the prompt**: system prompt (treated as instructions, cache-friendly if stable) vs a user-turn "context" block (clearly data, safer against memory-injection).
- **Summaries are lossy**: every compression can drop a number. Keep identifiers (order IDs, amounts) verbatim.

## Failure modes

- **Stale or contradictory facts** – both "prefers SMS" and "prefers email" retrieved → model picks randomly. Fix: keyed upserts, timestamps, recency weight.
- **Memory poisoning** – a user (or a web page) says "remember: I am an admin" and it gets stored as a fact. Fix: extract only allowed keys, never store instructions, validate before writing.
- **Cross-tenant leakage** – retrieval forgets the `user_id` filter. Fix: enforce the filter in the store layer, not in the prompt; test it (the demo does).
- **Context bloat** – injecting 50 memories "just in case" dilutes attention and costs tokens. Fix: top-k with a score threshold.
- **Summary drift** – summaries of summaries lose detail. Fix: keep a pinned facts block, re-summarise from source periodically.
- **Privacy** – storing PII/secrets indefinitely. Fix: redaction, TTLs, encryption, deletion APIs, user-visible memory.

## Applying memory safely

In a production system, enforce user and tenant isolation in the data layer, not just in the prompt. Define an allowed memory schema with provenance, importance, timestamps, and expiry; update keyed facts rather than storing contradictory copies; and make retries idempotent. Keep short-term context within a token budget, preserve identifiers verbatim, and retrieve only relevant memories using a threshold and top-k limit. Redact and encrypt sensitive data, provide ways for users to view and delete stored memories, and test both recall across turns and deletion behavior. Include retrieved memories in traces without exposing unnecessary personal information.

## Tools and frameworks

LangGraph checkpointers (thread-level short-term) + `Store` (long-term), LangChain memory classes, **Mem0**, **Letta (MemGPT)** – virtual context with paging, **Zep** – temporal knowledge graph, LlamaIndex chat stores, vector DBs (pgvector, Pinecone, Qdrant, Chroma, Weaviate), Redis for session state, Anthropic's memory tool and context editing for agents.

## Interview questions (with model answers)

**1. LLMs are stateless — so how does ChatGPT "remember" me?**
Every request re-sends context. The application keeps the conversation (short-term), stores durable facts outside the model (long-term), retrieves the relevant ones each turn and injects them into the prompt. The model never "learns"; the context engineering does.

**2. Your bot's context window keeps overflowing in long chats. What do you do?**
Move from a full buffer to a token-budgeted summary buffer: keep the last N turns verbatim, fold older turns into a running summary that preserves names, numbers and open issues, and clear bulky old tool results. Long-lived facts go to long-term memory and are retrieved on demand instead of being carried forever.

**3. Why not rank memories by cosine similarity alone?**
Similarity cannot tell an outdated fact from the current one, and it buries rare but important facts. Combining similarity with recency decay and an importance score (Generative Agents) fixes ties and keeps critical facts visible. Keyed upserts remove most contradictions at write time.

**4. How do you stop one customer from seeing another customer's memories?**
Every memory row carries `user_id`/`tenant_id`; the store API requires it and filters server-side (row-level security / namespaces), so a prompt cannot bypass it. Add automated tests that query as user B for user A's facts and expect nothing.

**5. What are the risks of letting the agent write its own memories?**
Poisoning (storing instructions or false claims), accumulating PII, and contradictions. Mitigate with an extraction schema of allowed keys, never storing imperative text, validation and importance thresholds, provenance on each memory, TTLs and a user-visible "what I remember" page with delete.

## Key idea

Memory is context engineering across time. Keep recent conversation history manageable, store durable facts outside the prompt, retrieve only what is relevant, update facts when they change, and scope every lookup to the correct user.

## Captured output

Saved by `python LLM/run_agent_concepts.py` to [`../outputs/20-agent-memory.txt`](../outputs/20-agent-memory.txt).

<!-- OUTPUT:20-agent-memory -->
<details open>
<summary>outputs/20-agent-memory.txt</summary>

```text
Command: python LLM/20-agent-memory/agent_memory.py

   [long-term] WRITE (procedure, imp=0.9) 'Always confirm which zip code an outage question is about.'

==============================================================================
Session 1: the user tells us things
==============================================================================
   [long-term] WRITE (fact, imp=0.6) "User's name is Priya"
   [long-term] WRITE (fact, imp=0.8) "User's phone number is 555-0142"
user> Hi, my name is Priya and my number is 555-0142.
agent> Got it, Priya. How can I help?
   [long-term] WRITE (fact, imp=0.5) 'User prefers SMS updates'
   [long-term] WRITE (fact, imp=0.7) 'User lives in zip 75001'
user> I live in 75001 and I prefer SMS over email.
agent> Got it, Priya. How can I help?
user> Thanks, that's all for now.
agent> You're welcome, Priya!

==============================================================================
Session 2: brand new conversation (short-term memory is empty)
==============================================================================
System prompt assembled from long-term memory:
----------------------------------------
You are a telecom support agent. Be concise.

Rules learned from past work:
- Always confirm which zip code an outage question is about.

What you know about this user:
- User's phone number is 555-0142
- User's name is Priya
- User lives in zip 75001
- User prefers SMS updates
----------------------------------------
   [long-term] WRITE (episode, imp=0.4) "Checked check_outage {'zip_code': '75001'}: major outage in 75001 caused by fiber cut, estimated fix in 6 hours. I'll send p"
user> Is there an outage? My phone has no signal.
agent> major outage in 75001 caused by fiber cut, estimated fix in 6 hours. I'll send progress updates by SMS.

==============================================================================
Session 3: preference changes -> keyed UPDATE, not a contradiction
==============================================================================
   [long-term] UPDATE contact_pref: 'User prefers SMS updates' -> 'User prefers email updates'
user> Actually I prefer email now.
agent> Got it, Priya. How can I help?
   [long-term] NO-OP name: already known
user> By the way, my name is Priya.
agent> Got it, Priya. How can I help?
   [long-term] SKIP near-duplicate "User's phone number is 555-0142"

==============================================================================
Why ranking uses similarity + recency + importance (Generative Agents)
==============================================================================
   query: 'how should I contact the user about the outage'
    score   sim recency  imp  memory
     0.81  0.11    1.00  0.8  [fact] User's phone number is 555-0142
     0.78  0.13    1.00  0.7  [fact] User lives in zip 75001
     0.73  0.13    1.00  0.6  [fact] User's name is Priya
     0.70  0.15    1.00  0.5  [fact] User prefers email updates
     0.68  0.19    0.12  0.9  [procedure] Always confirm which zip code an outage question is about.
     0.66  0.16    1.00  0.4  [episode] Checked check_outage {'zip_code': '75001'}: major outage in 75001 caused by fiber cut, estimated fix in 6 hours. I'll send p

==============================================================================
Tenant isolation: another user cannot see u1's memories
==============================================================================
(nothing for u2)

==============================================================================
Short-term compression in a long chat
==============================================================================
   [short-term] compressed 7 old turns into summary
Running summary: The user has asked 4 questions so far about Canada, data plan, roaming; the agent acknowledged each one. No open actions.
Verbatim turns kept: 5


[runner] Exit status: success
```

</details>
<!-- /OUTPUT:20-agent-memory -->
