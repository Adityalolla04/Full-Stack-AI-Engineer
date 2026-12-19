# 21b. Multi-Agent Systems with CrewAI (Agent · Task · Crew)

## In simple words

CrewAI models a multi-agent system like a team at work:

- **Agent** = *who* — a role with a goal, a backstory, tools and an LLM.
- **Task** = *what* — an instruction with an expected output, an owner, and inputs from earlier tasks.
- **Crew** = *how* — the team plus a **Process** (sequential or hierarchical) that decides the order and who does what.

This folder rebuilds the telecom example from [`../multi_agent_systems.py`](../multi_agent_systems.py) with CrewAI, with each concept in its own file.

## Folder layout

| File | Concept |
|---|---|
| [`config/agents.yaml`](config/agents.yaml) | Agent text: `role`, `goal`, `backstory` (with `{customer_phone}` placeholders) |
| [`config/tasks.yaml`](config/tasks.yaml) | Task text: `description`, `expected_output`, default `agent` |
| [`tools.py`](tools.py) | Tools: `@tool` functions + a `BaseTool` subclass with a business rule (credit limit) |
| [`agents.py`](agents.py) | Agent factories: tools, `llm`, `allow_delegation`, `max_iter`, `verbose` |
| [`tasks.py`](tasks.py) | Task factories: `context` dependencies, `output_pydantic=CaseReport` |
| [`crew.py`](crew.py) | `@CrewBase` class with `@agent` / `@task` / `@crew`; sequential and hierarchical crews |
| [`mock_llm.py`](mock_llm.py) | Offline LLM: a subclass of CrewAI's `BaseLLM`, so the crew runs with no API key |
| [`main.py`](main.py) | `crew.kickoff(inputs={...})` for three scenarios |

## Run it

CrewAI is installed **only in this folder's venv** (tested with `crewai==1.15.54`, Python 3.12):

```bash
cd LLM/21-multi-agent-systems/crewai
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt      # Windows (bin/python on macOS/Linux)
.venv\Scripts\python main.py                                 # offline mock LLM
.venv\Scripts\python main.py --verbose                       # CrewAI's own step-by-step logs
```

Real Claude: `pip install "crewai[anthropic]"`, set `ANTHROPIC_API_KEY`, and `crew.py` switches to `LLM(model="anthropic/claude-opus-5-5")` automatically.

## The scenario

Inputs: `customer_phone=555-0142`, `zip_code=75001`, complaint *"No service since this morning, and I got a text that my SIM was changed."*

| Task | Owner (sequential) | Tools | Context in |
|---|---|---|---|
| `network_task` | Network Specialist | `check_outage` | – |
| `billing_task` | Billing Specialist | `get_bill`, `issue_credit` | network |
| `fraud_task` | Fraud Analyst | `check_sim_swap`, `get_account` | network |
| `report_task` | Support Lead | – | network, billing, fraud → **`CaseReport`** (pydantic) |

Run 2 uses `555-0177` in `94105` (no outage) — the same crew now rates the SIM swap **high** risk. Run 3 is the **hierarchical** crew: a manager LLM delegates each task.

## CrewAI concepts in depth

### Agent
```python
Agent(role="Fraud Analyst", goal="Assess account-takeover risk...", backstory="You work on the fraud team...",
      tools=[check_sim_swap_tool, get_account_tool], llm=llm,
      allow_delegation=False, max_iter=4, verbose=True)
```
- `role`/`goal`/`backstory` are compiled into the agent's system prompt. `role` is also the name other agents use when delegating.
- `tools` – least privilege: only billing can move money.
- `llm` – per agent, so you can mix cheap and strong models. **Give each agent its own LLM object**: CrewAI sums usage per agent, so one shared instance is counted once per agent (we hit this: 28 "requests" reported for 7 real calls until each agent got its own LLM).
- `max_iter` caps the think → act → observe loop; `max_execution_time`, `max_rpm`, `reasoning`, `memory`, `respect_context_window` are other production knobs.

### Task
```python
Task(description="Check whether the SIM for {customer_phone} was swapped...", expected_output="SIM facts, risk, reason",
     agent=fraud_analyst, context=[network_task])
```
- `expected_output` is shown to the agent and acts as the acceptance criteria.
- `context=[...]` injects the *outputs* of earlier tasks — this is how information flows between agents.
- `output_pydantic` / `output_json` parse the final answer into a validated model (`CaseReport` here). Also: `output_file`, `guardrail` (validate/retry a task output), `async_execution`, `human_input`, `callback`.

### Crew and Process
```python
Crew(agents=[...], tasks=[...], process=Process.sequential)                     # fixed order
Crew(agents=[...], tasks=[...], process=Process.hierarchical, manager_llm=llm)  # manager delegates
```
- **Sequential**: tasks run in list order, each on its own `agent`; outputs flow through `context`. Predictable and cheap.
- **Hierarchical**: CrewAI creates a *Crew Manager* agent (from `manager_llm`, or your own `manager_agent`) that owns every task and uses the built-in `delegate_work_to_coworker` / `ask_question_to_coworker` tools. More adaptive, more LLM calls (15 vs 7 in our run). Gotcha we hit: if a task already has `agent=` set, the manager may only delegate to *that* agent — leave tasks unassigned (`tasks.unassigned_tasks`) to let the manager choose.
- `kickoff(inputs={...})` fills `{placeholders}` in YAML; `kickoff_for_each`, `kickoff_async` exist for batches.

### Tools
- `@tool("check_outage")` on a typed, documented function — schema generated from type hints, description from the docstring.
- `BaseTool` subclass with `args_schema` for validation and business rules (`IssueCreditTool` refuses credits above $15).
- Return errors as strings instead of raising, so the agent can read them and recover.
- Also available: `crewai_tools` (search, scraping, files, RAG), MCP server tools, caching per tool.

### Delegation
`allow_delegation=True` gives an agent the two coworker tools. Use it sparingly: it is powerful, but every delegation is another LLM round trip and a potential loop. Our specialists have it off; the Support Lead and the hierarchical manager have it on.

### Memory
`Crew(memory=True)` turns on CrewAI's memory (in 1.x a unified memory with LLM-based encoding and recall; older 0.x releases split it into short-term, long-term and entity memory). It needs an embedding model configured (`embedder=`), so this offline demo leaves it off. Knowledge sources (`knowledge_sources=`) add RAG over your documents.

### Flows
Flows are CrewAI's event-driven **orchestration layer** above crews — deterministic Python control flow with state:
```python
from crewai.flow.flow import Flow, start, listen, router

class SupportFlow(Flow):
    @start()
    def classify(self): ...
    @router(classify)
    def route(self): return "fraud" if self.state["risk"] == "high" else "normal"
    @listen("fraud")
    def run_fraud_crew(self): return TelecomSupportCrew().crew().kickoff(inputs=self.state)
```
Use **Crews** for autonomous collaboration and **Flows** for the deterministic skeleton around them (routing, retries, human feedback, persistence) — the same split as section 22 (workflows vs agents).

## How it maps to the hand-written version

| Hand-written (`multi_agent_systems.py`) | CrewAI |
|---|---|
| `Specialist(system, tools)` | `Agent(role, goal, backstory, tools)` |
| question passed to `run_specialist()` | `Task(description, expected_output)` |
| supervisor feeding network facts into the billing question | `Task(context=[network_task])` |
| supervisor with `ask_*` tools | `Process.hierarchical` + delegation tools |
| fixed blackboard controller order | `Process.sequential` |
| `run_agent()` loop + tool_result blocks | CrewAI agent executor (ReAct text or native tool calling) |
| `max_steps`, `max_handoffs` | `max_iter`, `max_execution_time` |
| JSON answer parsed by hand | `output_pydantic=CaseReport` |
| `MockLLM` policy | `OfflineMockLLM(BaseLLM)` |

**What the framework buys you**: conventions (YAML + decorators), built-in delegation, structured outputs, memory, Flows, tracing hooks. **What it costs**: hidden prompts (inspect them with `verbose=True`), more tokens per step, version churn — learn the hand-written loop first so you can debug the framework.

## Failure modes specific to CrewAI

- Manager delegates to the wrong coworker or loops → clear `role` names, specific task descriptions, `max_iter`.
- Final answer not valid JSON for `output_pydantic` → strict `expected_output`, a task `guardrail`, or `output_json`.
- Shared LLM instance → wrong token totals (see above).
- Hidden prompt growth: each task's context includes previous outputs → keep outputs short and structured.

## Interview questions (with model answers)

**1. Explain Agent, Task and Crew in one sentence each.**
An Agent is a role-playing LLM worker with a goal, backstory, tools and model; a Task is a unit of work with a description, expected output, owner and dependencies; a Crew is the team of agents plus a process that executes the tasks and passes outputs between them.

**2. Sequential vs hierarchical process?**
Sequential runs tasks in a fixed order, each on its assigned agent — predictable and cheap. Hierarchical adds a manager LLM that owns every task and delegates to coworkers via built-in tools — adaptive but more calls and less predictable. In our run: 7 LLM calls vs 15 for the same result.

**3. How does information move between agents in CrewAI?**
Through task `context` (earlier task outputs injected into a later task's prompt), through delegation tool inputs/outputs, and optionally through crew memory or Flow state.

**4. When would you use Flows instead of a hierarchical crew?**
When the control logic is known: routing, branching, retries, human approval, persistence. Flows give deterministic, testable orchestration and can call crews where open-ended collaboration is needed.

**5. How did you make a CrewAI project testable offline?**
By subclassing `BaseLLM` with a deterministic mock: CrewAI still builds the real prompts, parses ReAct output, executes the real tools and validates the pydantic output — only the model's text is scripted. The same seam lets you record/replay real model outputs in CI.

## Prompt: write the complete CrewAI concept yourself

Copy this into Claude (or any assistant) to generate a full study module like this one:

```text
You are a senior AI engineer and teacher. Write a complete, runnable learning module on CrewAI
(version-pin it and check that version's docs for exact APIs) for interview preparation.

Domain: a telecom support desk with synthetic data (phones 555-xxxx; zip 75001 has a fiber-cut
outage, 10001 has congestion). Tools: check_outage(zip), get_account(phone), get_bill(phone),
issue_credit(phone, amount, reason) with a $15 approval limit, check_sim_swap(phone).

Deliver separate files:
1. config/agents.yaml and config/tasks.yaml with {placeholders} filled by kickoff inputs.
2. tools.py - @tool functions and one BaseTool subclass with args_schema and a business rule.
3. agents.py - Network Specialist, Billing Specialist, Fraud Analyst, Support Lead
   (role, goal, backstory, least-privilege tools, llm, allow_delegation, max_iter, verbose).
4. tasks.py - tasks with expected_output, context dependencies, and a pydantic final report
   (output_pydantic).
5. crew.py - a @CrewBase class with @agent/@task/@crew; Process.sequential plus a
   Process.hierarchical variant using manager_llm (explain why tasks must be unassigned there).
6. main.py - crew.kickoff(inputs=...) for two customers and the hierarchical run.
7. An offline mock LLM (subclass crewai's BaseLLM) so it runs with no API key; use
   "anthropic/claude-opus-5-5" when ANTHROPIC_API_KEY is set.
8. A Flow example (@start, @router, @listen) that routes high-risk cases to the crew.
9. README.md explaining: Agent, Task, Crew, Process (sequential vs hierarchical), Tools,
   delegation, memory, knowledge, Flows, guardrails, structured outputs, token usage, how it maps
   to a hand-written agent loop, trade-offs, failure modes, a production checklist, and
   6 interview questions with model answers.
Run every file, paste the real output into the README, and list any API differences you found
between the docs and the installed version.
```

## Captured output

Saved by `python LLM/run_agent_concepts.py` to [`../../outputs/21-multi-agent-systems-crewai.txt`](../../outputs/21-multi-agent-systems-crewai.txt).

<!-- OUTPUT:21-multi-agent-systems-crewai -->
<details open>
<summary>outputs/21-multi-agent-systems-crewai.txt</summary>

```text
Command: python LLM/21-multi-agent-systems/crewai/main.py

LLM mode: offline mock (subclass of crewai BaseLLM)
Inputs: {'customer_phone': '555-0142', 'zip_code': '75001', 'complaint': 'No service since this morning, and I got a text that my SIM was changed.'}

Agents: ['Network Specialist', 'Billing Specialist', 'Fraud Analyst', 'Support Lead']
Tasks : ['network_task', 'billing_task', 'fraud_task', 'report_task']

==============================================================================
1) Process.sequential - each task runs on its own agent, outputs flow via context
==============================================================================
Real tool executions:
  check_outage({'zip_code': '75001'})
  get_bill({'phone': '555-0142'})
  check_sim_swap({'phone': '555-0142'})

--- task owned by: Network Specialist
Outage confirmed in zip 75001: major_outage caused by fiber cut, ETA 6 hours, 1240 customers affected.

--- task owned by: Billing Specialist
Amount due $85.00, due 2027-01-05. Recommended credit: $12 (6 outage hours x $2, cap $15).

--- task owned by: Fraud Analyst
SIM swapped 2h ago via retail store. Fraud risk: low, because the swap happened in an active outage zone, so the customer was most likely trying to restore service.

--- task owned by: Support Lead
{"customer_phone": "555-0142", "outage_confirmed": true, "outage_eta_hours": 6, "fraud_risk": "low", "recommended_credit_usd": 12.0, "next_actions": ["Apply the recommended outage credit", "Keep SIM-swap monitoring on for 72h", "Send the SMS update to the customer"], "customer_sms": "We're sorry: a fiber cut is affecting service in your area. Repairs are estimated within 6 hours. We've added a credit to your bill."}

Final structured output (Task.output_pydantic = CaseReport):
{
  "customer_phone": "555-0142",
  "outage_confirmed": true,
  "outage_eta_hours": 6,
  "fraud_risk": "low",
  "recommended_credit_usd": 12.0,
  "next_actions": [
    "Apply the recommended outage credit",
    "Keep SIM-swap monitoring on for 72h",
    "Send the SMS update to the customer"
  ],
  "customer_sms": "We're sorry: a fiber cut is affecting service in your area. Repairs are estimated within 6 hours. We've added a credit to your bill."
}

Token usage reported by CrewAI: total=5486 prompt=5164 completion=322 requests=7 (estimated by the offline mock)

==============================================================================
2) Same crew, different inputs (no outage -> SIM swap is high risk)
==============================================================================
Real tool executions:
  check_outage({'zip_code': '94105'})
  get_bill({'phone': '555-0177'})
  check_sim_swap({'phone': '555-0177'})

--- task owned by: Network Specialist
No known outage in zip 94105.

--- task owned by: Billing Specialist
Amount due $160.00, due 2027-01-02. Recommended credit: $0 (0 outage hours x $2, cap $15).

--- task owned by: Fraud Analyst
SIM swapped 1h ago via online. Fraud risk: high, because no outage explains the swap.

--- task owned by: Support Lead
{"customer_phone": "555-0177", "outage_confirmed": false, "outage_eta_hours": null, "fraud_risk": "high", "recommended_credit_usd": 0.0, "next_actions": ["Lock the account and require ID verification", "Reverse the SIM swap pending verification", "Call the customer on their verified backup number"], "customer_sms": "For your security we paused changes to your line. Please visit a store with photo ID or call us from your backup number."}

Final structured output (Task.output_pydantic = CaseReport):
{
  "customer_phone": "555-0177",
  "outage_confirmed": false,
  "outage_eta_hours": null,
  "fraud_risk": "high",
  "recommended_credit_usd": 0.0,
  "next_actions": [
    "Lock the account and require ID verification",
    "Reverse the SIM swap pending verification",
    "Call the customer on their verified backup number"
  ],
  "customer_sms": "For your security we paused changes to your line. Please visit a store with photo ID or call us from your backup number."
}

Token usage reported by CrewAI: total=5302 prompt=5014 completion=288 requests=7 (estimated by the offline mock)

==============================================================================
3) Process.hierarchical - a manager LLM delegates each task to a coworker
==============================================================================
Real tool executions:
  check_outage({'zip_code': '75001'})
  get_bill({'phone': '555-0142'})
  check_sim_swap({'phone': '555-0142'})
Manager delegations:
  manager -> Network Specialist: Customer 555-0142 in zip 75001 reports: "No service since this morning...
  manager -> Billing Specialist: Pull the current bill for 555-0142. Using the outage findings, recomme...
  manager -> Fraud Analyst: Check whether the SIM for 555-0142 was recently swapped. Combine that ...
  manager -> Support Lead: Write the final case report for 555-0142 using ALL specialist findings...

--- task owned by: Crew Manager
Outage confirmed in zip 75001: major_outage caused by fiber cut, ETA 6 hours, 1240 customers affected.

--- task owned by: Crew Manager
Amount due $85.00, due 2027-01-05. Recommended credit: $12 (6 outage hours x $2, cap $15).

--- task owned by: Crew Manager
SIM swapped 2h ago via retail store. Fraud risk: low, because the swap happened in an active outage zone, so the customer was most likely trying to restore service.

--- task owned by: Crew Manager
{"customer_phone": "555-0142", "outage_confirmed": true, "outage_eta_hours": 6, "fraud_risk": "low", "recommended_credit_usd": 12.0, "next_actions": ["Apply the recommended outage credit", "Keep SIM-swap monitoring on for 72h", "Send the SMS update to the customer"], "customer_sms": "We're sorry: a fiber cut is affecting service in your area. Repairs are estimated within 6 hours. We've added a credit to your bill."}

Final structured output (Task.output_pydantic = CaseReport):
{
  "customer_phone": "555-0142",
  "outage_confirmed": true,
  "outage_eta_hours": 6,
  "fraud_risk": "low",
  "recommended_credit_usd": 12.0,
  "next_actions": [
    "Apply the recommended outage credit",
    "Keep SIM-swap monitoring on for 72h",
    "Send the SMS update to the customer"
  ],
  "customer_sms": "We're sorry: a fiber cut is affecting service in your area. Repairs are estimated within 6 hours. We've added a credit to your bill."
}

Token usage reported by CrewAI: total=14817 prompt=13717 completion=1100 requests=15 (estimated by the offline mock)


[runner] Exit status: success
```

</details>
<!-- /OUTPUT:21-multi-agent-systems-crewai -->
