# 21. Multi-Agent Systems

A multi-agent system divides work among **specialist agents**, each with a focused role and a limited set of tools. A coordination pattern determines which specialists run, how they share results, and which component is responsible for the final answer. This can make a large task easier to organize, but it also adds hand-offs, latency, and places where information can be lost.

## Real-world example

A customer writes: *"My phone 555-0142 has no signal in 75001 since this morning, and I got a text that my SIM was changed. Can I get a credit?"* One message touches three teams: **network** (is there an outage?), **fraud** (is the SIM swap an account takeover?) and **billing** (what credit is fair?). A good answer needs all three — and the fraud verdict depends on the network facts: *a SIM swap during a local outage is usually the customer replacing a "broken" SIM, so it is lower risk.*

## Files and examples

| File | What it shows |
|---|---|
| [`multi_agent_systems.py`](multi_agent_systems.py) | The patterns **hand-written** on top of the shared agent loop in [`../common.py`](../common.py) (standard library only) |
| [`crewai/`](crewai/README.md) | The **same idea rebuilt with CrewAI**, split into `agents.py`, `tasks.py`, `crew.py`, `tools.py`, YAML config and `main.py` |

```bash
python LLM/21-multi-agent-systems/multi_agent_systems.py               # offline mock
USE_CLAUDE=1 python LLM/21-multi-agent-systems/multi_agent_systems.py  # real Claude
```

## Coordination patterns

The script implements the supervisor, hand-off, and blackboard patterns described below.

### 1. Supervisor / orchestrator ("agents as tools")
A supervisor agent has **no data tools**; its tools are `ask_network`, `ask_billing`, `ask_fraud`. Each tool call runs a full specialist agent and returns its answer as the tool result. Independent questions are asked in parallel (one turn, two tool calls); dependent ones sequentially (billing needs the outage hours from network).
- Central control makes the flow easier to audit and gives one place to enforce policy.
- Each delegation adds an LLM hop, and the supervisor's context grows as it receives answers.

### 2. Hand-off / swarm
A triage agent **transfers** the conversation (`transfer_to_billing`). The active agent changes and talks to the user directly; history travels with the customer. If network and billing keep passing the task back and forth, a `max_handoffs` cap returns a human escalation.
- Specialists can take over the conversation with fewer hops (as in OpenAI Agents SDK hand-offs or a LangGraph swarm).
- There may be no single component with the full picture, so hand-off loops need a cap.

The hand-off limit returns a human escalation when it is reached. In the captured run below, the mock agent stops at its per-agent step limit before completing the hand-off examples; the hand-off cap is a separate safeguard.

### 3. Blackboard
Agents never message each other. They **read and write a shared state**; a deterministic controller fires whichever expert's preconditions are met (`account → sim_swap → outage → risk → decision`). The same input always produces the same trace.
- Experts remain decoupled, the trace is replayable, and adding another expert is straightforward.
- The shared state needs a well-designed schema, and the interaction is less conversational.

### Other patterns to name in interviews
- **Sequential pipeline** – A → B → C with fixed order (CrewAI `Process.sequential`).
- **Hierarchical** – a manager agent assigns tasks to workers (CrewAI `Process.hierarchical`).
- **Debate / critic** – agents argue or one reviews another; a judge decides.
- **Group chat** – agents share one conversation with a speaker-selection policy (AutoGen).
- **Network / peer-to-peer** – any agent may call any other (most flexible, hardest to control).

## Design trade-offs

- **Single agent first.** One agent with good tools is cheaper, faster and easier to debug. Go multi-agent when the tool list or prompt is too big for one context, when tasks are genuinely parallel, or when you need separation of privileges.
- **Context isolation is the real benefit.** Each specialist starts with a clean, small context; the supervisor only sees summaries. The cost: information can be lost at every hand-over — delegation messages must carry *all* facts ("it cannot see this conversation").
- **Cost and latency multiply.** Multi-agent research systems are reported to use several times more tokens than a single chat; budget per agent.
- **Least privilege.** Only billing can touch money; fraud cannot issue credits.
- **Determinism vs autonomy.** Blackboard/sequential = predictable; manager/swarm = adaptive but harder to test.

## Failure modes

- **Infinite delegation / ping-pong** → hop caps, escalation to a human.
- **Lost context at hand-off** → structured hand-off payloads, shared state.
- **Conflicting answers** between agents → one owner for the final answer, explicit tie-break rules.
- **Error amplification** – one specialist's hallucination becomes another's "fact" → ground every claim in tool results, verify before acting.
- **Runaway cost** → per-agent token budgets, max_iter, tracing of every hop.
- **Prompt injection spreading** through agent messages → treat other agents' outputs as untrusted data.

## Putting a multi-agent system into production

Give each agent a clear role, goal, and tool allowlist, and define a structured hand-off payload that carries the facts the next agent needs. Cap hand-offs, per-agent steps, and tokens per request. Assign one component to own and validate the final answer, and trace every agent hop and tool call under a shared trace ID. Evaluate each specialist and the full workflow against a single-agent baseline. Require human approval for money movement and account changes.

## Tools and frameworks

**CrewAI** (role-based crews, sequential/hierarchical, Flows), **LangGraph** (supervisor & swarm libraries on a state graph), **OpenAI Agents SDK** (agents + hand-offs), **Microsoft AutoGen / AG2** (conversational group chat), **Claude Agent SDK** (subagents), Google ADK, MetaGPT. Protocols: **MCP** (tools/context) and **A2A** (agent-to-agent).

## Interview questions (with model answers)

**1. When would you NOT use a multi-agent system?**
When one agent with a focused toolset can do the job. Multi-agent adds latency, cost and new failure modes (lost context, loops). I'd start single-agent, measure with evals, and split only when the prompt/tool list is overloaded, work is parallelisable, or privileges must be separated.

**2. Supervisor vs hand-off — what is the difference?**
In a supervisor pattern the boss calls specialists like functions and keeps control; it always writes the final answer. In a hand-off pattern control moves: the specialist becomes the active agent and talks to the user. Supervisor = central, auditable, more hops; hand-off = fewer hops, decentralised, needs loop caps.

**3. How do agents share information?**
Three ways: messages (delegation input/output text), shared state (blackboard / graph state), or task context (CrewAI passes earlier task outputs). Explicit shared state is the most reliable because nothing depends on an agent remembering to repeat a fact.

**4. How do you stop two agents passing a task back and forth forever?**
A hop counter in the orchestrator with a hard cap (`max_handoffs`), escalation to a human when it is hit, per-agent `max_iter`, and tracing to see the loop. In the captured run, the mock agent reaches its per-agent step limit before completing the hand-offs; the hop cap is a separate safeguard.

**5. How would you evaluate a multi-agent system?**
Unit-level evals per specialist (right tool, right answer), end-to-end evals on the final output, trajectory checks (which agents were called, in what order, how many hops), cost/latency per request, and a single-agent baseline to prove the extra complexity pays off.

## Key idea

Multi-agent design is useful for separating context and privileges, not for guaranteeing better answers. Start with one agent, then choose a supervisor, hand-off, blackboard, sequential, or hierarchical pattern only when its control and collaboration trade-offs fit the task. Bound every loop.

## Captured output

Saved by `python LLM/run_agent_concepts.py` to [`../outputs/21-multi-agent-systems.txt`](../outputs/21-multi-agent-systems.txt) (the CrewAI run is in [`../outputs/21-multi-agent-systems-crewai.txt`](../outputs/21-multi-agent-systems-crewai.txt)).

<!-- OUTPUT:21-multi-agent-systems -->
<details open>
<summary>outputs/21-multi-agent-systems.txt</summary>

```text
Command: python LLM/21-multi-agent-systems/multi_agent_systems.py


==============================================================================
1) SUPERVISOR - specialists are tools; the supervisor keeps control
==============================================================================
user> My phone 555-0142 has no signal in 75001 since this morning, and I got a text that my SIM was changed. Can I get a credit?
   supervisor -> ask_network
      [network specialist] tools=['check_outage'] -> major outage in 75001 caused by fiber cut, estimated fix in 6 hours.
   supervisor -> ask_fraud
      [fraud specialist] tools=['check_sim_swap'] -> SIM for 555-0142 was swapped 2h ago via retail store.
   supervisor -> ask_billing
      [billing specialist] tools=['get_bill'] -> Bill for 555-0142: $85.00 due 2027-01-05. Recommended outage credit: $12.
supervisor> Here is what our teams found:
 - major outage in 75001 caused by fiber cut, estimated fix in 6 hours.
 - SIM for 555-0142 was swapped 2h ago via retail store.
 - Bill for 555-0142: $85.00 due 2027-01-05. Recommended outage credit: $12.
   supervisor steps=3  supervisor token usage={'input_tokens': 1475, 'output_tokens': 253}

==============================================================================
2) HAND-OFF / SWARM - triage transfers control; max_handoffs stops ping-pong
==============================================================================
user> Why is my bill for 555-0199 so high this month?
   [triage] answered after 0 hand-off(s)
agent> Stopped: step limit reached before a final answer.

user> No signal in 10001 and maybe I was overcharged, phone 555-0199.   (network and billing keep passing it back and forth)
   [triage] answered after 0 hand-off(s)
agent> Stopped: step limit reached before a final answer.

==============================================================================
3) BLACKBOARD - shared state; a controller picks which expert runs next
==============================================================================

case 555-0142:
   user           wrote phone = 555-0142
   account        wrote account = {'zip': '75001', 'tenure_years': 6}
   fraud-signals  wrote sim_swap = True
   network        wrote outage = True
   risk-scorer    wrote risk = low (0.2)
   decision       wrote decision = allow, send outage SMS

case 555-0177:
   user           wrote phone = 555-0177
   account        wrote account = {'zip': '94105', 'tenure_years': 3}
   fraud-signals  wrote sim_swap = True
   network        wrote outage = False
   risk-scorer    wrote risk = high (0.7)
   decision       wrote decision = lock account + call customer

==============================================================================
Which pattern when?
==============================================================================
   supervisor : central control, easy to audit, one extra LLM hop per delegation
   hand-off   : fewer hops, the specialist talks to the user, needs loop caps
   blackboard : many independent experts, deterministic order, easy to replay
   single agent with all tools: still the right default until tools/prompts get too big


[runner] Exit status: success
```

</details>
<!-- /OUTPUT:21-multi-agent-systems -->
