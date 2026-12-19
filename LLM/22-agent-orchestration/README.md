# 22. Agent Orchestration (Workflows and State Graphs)

Orchestration defines the **control flow around LLM calls**: which steps run, what is checked between them, which tasks can run in parallel, when to retry or stop, how state survives a failure, and when a person must approve an action. Most systems combine deterministic workflows with smaller agentic steps:

- **Workflows** – *your code* decides the path; LLMs fill in steps. Predictable, testable, cheap.
- **Agents** – *the model* decides the path in a loop with tools. Flexible, but harder to predict.

In practice, many production systems use a workflow for the overall process and let an agent handle only the steps that need flexible reasoning.

## Example: handling an outage credit

A telecom outage desk: extract the zip code → check the outage API → draft a notice → shorten it to an SMS, with **gates** so a bad step stops the chain early. Credits run through a **state graph**: classify → look up the outage (the API is flaky, so retry with backoff) → compute the credit → if it is over **$15, pause for a supervisor** → resume exactly where it stopped → apply the credit → reply.

## Run the example

```bash
python LLM/22-agent-orchestration/agent_orchestration.py               # offline mock
USE_CLAUDE=1 python LLM/22-agent-orchestration/agent_orchestration.py  # real Claude for the LLM steps
```

## Part A: workflow patterns

These are the building blocks from Anthropic's *Building effective agents*.

| Pattern | How it works | Use when | In the demo |
|---|---|---|---|
| **Prompt chaining** | Fixed sequence of LLM calls; output of one is input to the next; programmatic **gates** in between | Task splits cleanly into steps; trade latency for accuracy | extract → draft → SMS; the gate stops `30301` (no outage) before any drafting |
| **Routing** | Classify the input, send it to a specialised prompt/model/flow | Distinct categories that need different handling or models | billing / network / fraud / FAQ flows |
| **Parallelization – sectioning** | Independent sub-tasks run at the same time | Latency matters, sub-tasks don't depend on each other | outage + bill + SIM checks via `asyncio.gather` (~50 ms instead of ~150 ms) |
| **Parallelization – voting** | Same task N times, aggregate (majority, threshold) | Need higher confidence; noisy judgments | 5 fraud judges, majority wins; prints the error-rate maths |
| **Orchestrator-workers** | An LLM plans sub-tasks *at runtime*, workers execute, a synthesiser merges | Number/kind of sub-tasks is not known in advance | plan one worker per zip mentioned, then a regional summary |
| **Evaluator-optimizer** | Generator writes, evaluator critiques against criteria, loop with a round cap | Clear evaluation criteria and iterative refinement helps | SMS must be ≤160 chars, have the ETA, no "guarantee", include opt-out; passes in round 3 |

## Part B: a small state graph

| Concept | What it means | In the code |
|---|---|---|
| **State** | One dict shared by all nodes | `{"message", "phone", "credit", ...}` |
| **Nodes return partial updates** | A node returns only the keys it changes; the runtime merges | `return {"credit": 25.0}` |
| **Edges & conditional edges** | Static next step, or a router function over the state | `add_conditional_edges("approval", lambda s: "apply_credit" if s["approved"] else "reply")` |
| **Retry policy** | Retry transient failures with exponential backoff + jitter | `lookup_outage` fails twice, succeeds on attempt 3 |
| **Checkpointer** | Save state after *every* node, keyed by `thread_id` | `MemorySaver` (LangGraph: SQLite/Postgres savers) |
| **Interrupt / resume** | A node raises `Interrupt`; state is saved; later `invoke(None, thread_id, resume="approve")` continues at that node | $25 credit on thread B pauses at `approval` |
| **Time travel / audit** | The checkpoint list is a full history of the run | printed at the end |

Why it matters: an agent that waits hours for a human approval cannot keep a Python process alive. **Durable execution** (checkpoint → stop → resume anywhere) is what LangGraph, Temporal and similar engines provide.

### Backoff + jitter

`delay = initial * backoff^attempt * (1 ± jitter)` — exponential so you don't hammer a struggling service, jitter so thousands of clients don't retry in lockstep (thundering herd). Retry only **transient** errors (timeouts, 429, 5xx), never validation errors, and make side-effecting steps **idempotent** before retrying them.

## Design trade-offs

- **Workflow vs agent**: start with the simplest thing (one call + retrieval), add workflow steps, and only give the model control of the path when the path truly can't be known in advance.
- **Chaining** buys accuracy and debuggability with latency; **parallelism** buys latency with cost.
- **Voting** helps only if errors are somewhat independent; samples from the same model are correlated.
- **Evaluator loops** need a hard round cap and a fallback (human) — the critic can be wrong too.
- **Frameworks** give persistence, streaming and visual graphs, but hide prompts and add dependencies; small flows are often clearer in plain code.

## Failure modes

- No gate → a bad extraction flows through every later step ("garbage in, eloquent garbage out").
- Router misclassifies → wrong flow; log router decisions and evaluate the router separately.
- Unbounded loops (evaluator, agent) → round caps, token budgets.
- Retrying non-idempotent steps → double credits; use idempotency keys.
- Lost state on crash or deploy → checkpoint after each node; resume by `thread_id`.
- Human approval with stale data → re-validate state on resume.

## Production considerations

Give each step a defined input and output, then validate its schema, grounding, or business rules before continuing. Set timeouts for model and tool calls; retry only transient failures, using backoff and jitter. Make side effects idempotent and checkpoint state in durable storage so a run can resume by `thread_id`. Add human review for financial actions, account changes, and uncertain cases. Bound the number of rounds and steps, token use, and wall-clock time. Trace each node and evaluate both individual steps and the complete workflow.

## Tools and frameworks

**LangGraph** (state graphs, checkpointers, `interrupt`, `Command`), **CrewAI Flows**, LlamaIndex Workflows, **Temporal** / AWS Step Functions / Prefect / Airflow for durable execution, Claude Agent SDK, OpenAI Agents SDK, Mastra (TypeScript), Haystack pipelines, DSPy (optimise prompts in a pipeline).

## Interview questions (with model answers)

**1. What is the difference between a workflow and an agent?**
In a workflow, code defines the control flow and LLMs execute steps; in an agent, the LLM chooses the next action in a loop using tools. Workflows are predictable and cheaper; agents handle open-ended tasks. I default to workflows and add agency only where the path can't be predetermined.

**2. Explain the evaluator-optimizer pattern and its risks.**
A generator produces a draft, an evaluator scores it against explicit criteria and returns feedback, and the loop repeats until it passes. Risks: infinite loops (cap rounds), an evaluator that is wrong or too lenient (use code checks where possible), and cost growth. Always define a fallback when the cap is hit.

**3. How does human-in-the-loop work in a graph framework?**
A node raises an interrupt; the runtime checkpoints the full state under a thread ID and returns. The process can stop. When the human responds, you invoke the graph again with the same thread ID and the decision; it reloads the checkpoint and continues at the interrupted node.

**4. Why exponential backoff with jitter?**
Exponential backoff gives a failing dependency time to recover; jitter randomises retry timing so many clients don't retry simultaneously and cause another spike. Combine with retry limits, retrying only transient errors, and idempotent operations.

**5. When would you use orchestrator-workers instead of parallel sectioning?**
Sectioning is for sub-tasks you know in advance (always check outage, bill and SIM). Orchestrator-workers is for when the sub-tasks depend on the input — e.g. a report covering however many regions the user mentions — so an LLM plans them at runtime.

## Key idea

Orchestration makes a sequence of model and tool calls easier to control. Gates, routing, bounded loops, transient-error retries, checkpoints, and human approval let deterministic application code manage the parts that should not be left to the model.

## Captured output

Saved by `python LLM/run_agent_concepts.py` to [`../outputs/22-agent-orchestration.txt`](../outputs/22-agent-orchestration.txt).

<!-- OUTPUT:22-agent-orchestration -->
<details open>
<summary>outputs/22-agent-orchestration.txt</summary>

```text
Command: python LLM/22-agent-orchestration/agent_orchestration.py


==============================================================================
A1) Prompt chaining with gates
==============================================================================
input: 'Customer in 75001 says nothing works'
  step 1 extract -> {'zip_code': '75001'}
  step 2 draft   -> Service alert for 75001: fiber cut is affecting service. Crews are working on it; estimated restore in about 6 hours.
  step 3 sms     -> Alert 75001: fiber cut is affecting service. estimated restore in about 6 hours. (80 chars)
  chain complete
input: 'Customer in 30301 says data is slow'
  step 1 extract -> {'zip_code': '30301'}
  gate failed: no known outage for 30301 -> stop, no LLM calls wasted

==============================================================================
A2) Routing - classify once, then a specialised flow
==============================================================================
  My bill has a $20 charge I don't know                => billing  -> billing flow: get_bill + credit policy (cheaper model is fine)
  No signal at home since 8am                          => network  -> network flow: check_outage + ETA
  Someone swapped my SIM, I think I'm hacked           => fraud    -> fraud flow: lock account, strongest model, human review
  How do I set up voicemail?                           => general  -> FAQ flow: retrieval over help articles

==============================================================================
A3) Parallelization - sectioning with asyncio.gather
==============================================================================
  outage {"zip_code": "75001", "status": "major_outage", "cause": "fiber cut", "eta_hours": 6, "aff
  bill   {"phone": "555-0142", "amount_due": 85.0, "due_date": "2027-01-05", "line_items": [["Unlim
  sim    {"phone": "555-0142", "swapped": true, "hours_ago": 2, "channel": "retail store"}
  3 checks in 66 ms (sequential would be ~150 ms)

==============================================================================
A3) Parallelization - voting (5 noisy judges, majority wins)
==============================================================================
  votes=['fraud', 'fraud', 'legit', 'fraud', 'fraud'] -> fraud (4/5)
  one judge is wrong 30% of the time; a majority of 5 is wrong 16.3% (if errors are independent - real LLM samples are correlated, so gains are smaller)

==============================================================================
A4) Orchestrator-workers - the plan is decided at runtime
==============================================================================
  orchestrator planned 3 sub-tasks (decided at runtime): [{'worker': 'outage_report', 'zip_code': '75001'}, {'worker': 'outage_report', 'zip_code': '10001'}, {'worker': 'outage_report', 'zip_code': '94105'}]
    worker[outage_report] 75001: major_outage, ETA 6h
    worker[outage_report] 10001: degraded, ETA 2h
    worker[outage_report] 94105: no_known_issue
  Regional summary: 75001: major_outage, ETA 6h | 10001: degraded, ETA 2h | 94105: no_known_issue

==============================================================================
A5) Evaluator-optimizer - generate, critique, repeat (round cap 4)
==============================================================================
  round 1: Your service is down. We guarantee it will be fixed soon!!! Thank you ...
           evaluator -> {'pass': False, 'problems': ['too long (179 chars > 160)', "contains a promise ('guarantee')", 'missing the ETA', 'missing opt-out text']}
  round 2: Your service is down due to a fiber cut. We guarantee a fix in 6 hours...
           evaluator -> {'pass': False, 'problems': ["contains a promise ('guarantee')", 'missing opt-out text']}
  round 3: Outage in 75001 (fiber cut). Estimated fix: 6 hours. Reply STOP to opt...
           evaluator -> {'pass': True, 'problems': []}
  final SMS: Outage in 75001 (fiber cut). Estimated fix: 6 hours. Reply STOP to opt out.

==============================================================================
B) Mini state graph - retries, checkpoints, conditional edges, human-in-the-loop
==============================================================================

thread A: small credit, flaky outage API (retries with backoff + jitter)
   step 1: classify       update={'intent': 'network'}  -> next=lookup_outage
     ! lookup_outage attempt 1 failed (outage API timeout); backoff 20 ms + jitter -> sleep 21 ms
     ! lookup_outage attempt 2 failed (outage API timeout); backoff 40 ms + jitter -> sleep 31 ms
   step 2: lookup_outage  update={'outage_hours': 6}  -> next=compute_credit
   step 3: compute_credit update={'credit': 10.0}  -> next=approval
   step 4: approval       update={'approved': True}  -> next=apply_credit
   step 5: apply_credit   update={'credit_id': 'CR-0001'}  -> next=reply
   step 6: reply          update={'reply': 'Applied $10.00 credit (CR-0001).'}  -> next=__end__
   final reply: Applied $10.00 credit (CR-0001).

thread B: $25 credit needs a human (> $15 threshold)
   step 1: classify       update={'intent': 'network'}  -> next=lookup_outage
   step 2: lookup_outage  update={'outage_hours': 2}  -> next=compute_credit
   step 3: compute_credit update={'credit': 25.0}  -> next=approval
   INTERRUPT at 'approval': Approve a $25.00 credit for 555-0199?
   paused: Approve a $25.00 credit for 555-0199?   (state is saved; the process could even restart)
   ... supervisor clicks APPROVE ...
   resuming thread B at node 'approval' (checkpoint step 3)
   step 4: approval       update={'approved': True}  -> next=apply_credit
   step 5: apply_credit   update={'credit_id': 'CR-0002'}  -> next=reply
   step 6: reply          update={'reply': 'Applied $25.00 credit (CR-0002).'}  -> next=__end__
   final reply: Applied $25.00 credit (CR-0002).

thread C: billing question takes the other branch
   step 1: classify       update={'intent': 'billing'}  -> next=reply
   step 2: reply          update={'reply': 'Routed to the general queue.'}  -> next=__end__
   final reply: Routed to the general queue.

checkpoint history (time travel / audit):
   thread A: classify@1 -> lookup_outage@2 -> compute_credit@3 -> approval@4 -> apply_credit@5 -> reply@6
   thread B: classify@1 -> lookup_outage@2 -> compute_credit@3 -> approval(paused)@3 -> approval@4 -> apply_credit@5 -> reply@6
   thread C: classify@1 -> reply@2


[runner] Exit status: success
```

</details>
<!-- /OUTPUT:22-agent-orchestration -->
