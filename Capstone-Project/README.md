# Capstone: FrontDesk

[![Capstone CI/CD](https://github.com/Adityalolla04/Full-Stack-AI-Engineer/actions/workflows/capstone.yml/badge.svg)](https://github.com/Adityalolla04/Full-Stack-AI-Engineer/actions/workflows/capstone.yml)

**A forward deployed engineering project.** One small product, set up for three very different customers without changing its code.

![FrontDesk review screen](docs/screenshot.png)

## The problem

Every organisation gets the same kinds of messages: *Can I move my appointment? Where is my refund? Do I need a permit?* Staff read each one, work out who should handle it, look up the policy and type the answer again.

FrontDesk does the first pass and a person makes the decision:

```mermaid
flowchart LR
    A[Request] --> B[Remove private numbers]
    B --> C{Urgent phrase?}
    C -- yes --> U[Fixed safety wording<br/>top of the queue]
    C -- no --> T[Choose team]
    T --> S{Policy found?}
    S -- no --> N[Needs a person]
    S -- yes --> D[Draft with its source]
    U --> R[Person edits,<br/>approves or closes]
    N --> R
    D --> R
    R -- approved --> W[Customer's own system]
```

**Nothing is sent until a person approves it.**

## Why this is forward deployed engineering

A forward deployed engineer takes a product into a customer's real environment and makes it work there. That means keeping the shared core small and putting each customer's differences in configuration.

| Customer (fictional) | Segment | What is different |
|---|---|---|
| Sunrise Family Clinic | Healthcare | Clinical questions are never drafted |
| Northstar Home Goods | Retail | Product-safety reports count as urgent |
| City of Riverbend | Local government | Downed lines and flooding count as urgent |

Each one is a folder in [customers](customers) holding settings, policies and test questions. The Python code is identical for all three.

## Run it

You need Python 3.11 or newer. No API key is needed.

**Windows PowerShell**, from the repository root:

```powershell
Set-Location Capstone-Project
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m uvicorn app.main:app --port 8000
```

**macOS or Linux:**

```bash
cd Capstone-Project
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m uvicorn app.main:app --port 8000
```

Open <http://127.0.0.1:8000>, pick a customer and click a sample. The API is documented at <http://127.0.0.1:8000/docs>.

With Docker instead: `docker compose up --build`

## Test it

Use the same Python as above (`.\.venv\Scripts\python` or `.venv/bin/python`):

```text
python -m pytest
python -m evals.run_evals
```

The tests check the code. The evals check whether each customer's setup gives good answers.

## Results, including the bad one

Measured on 2026-12-21 in offline mode. "Tuned" questions were used while setting up the packs. "Held-out" questions were not, so they are the honest estimate. Both sets are small and were written for this project; they are not real customer messages.

| Check | Tuned | Held-out |
|---|---|---|
| Urgent message caught | 13/13 | **3/9** |
| Routine message not marked urgent | 54/54 | 21/21 |
| Right team | 66/67 | 20/30 |
| Right policy cited | 40/41 | 12/15 |
| Left for a person when no policy fits | 13/13 | 5/6 |

**The main lesson:** a perfect tuned score hid a serious weakness. A list of urgent phrases misses anything worded differently, such as "my baby is turning blue". All six missed messages were left for a person with no draft, and undrafted requests are queued ahead of routine ones. That softens the problem but does not solve it, so **this version should not be relied on to detect emergencies.** The [rollout plan](docs/03-rollout-plan.md) makes fixing it a condition of going live.

## Add your own customer

```text
python -m app.new_customer corner-bakery --name "Corner Bakery" --industry "food service"
```

Edit the new folder's `config.yaml` and `policies/`, add test questions to `evals.jsonl`, run the evals and restart the app.

## Use Claude for the drafts (optional)

Offline mode quotes the policy word for word. Claude mode writes a reply to fit the question, using only the policies that were found. If Claude fails or cites a policy it was not given, the offline quote is used instead.

```powershell
.\.venv\Scripts\python -m pip install -r requirements-claude.txt
$env:DRAFTER = "claude"
$env:ANTHROPIC_API_KEY = "your-key"
.\.venv\Scripts\python -m uvicorn app.main:app --port 8000
```

This mode is tested with a stand-in for the API. Run the evals with it switched on before trusting it. Each drafted request is a paid API call.

## The engagement, start to finish

1. [Discovery](docs/01-discovery.md): what to ask, and what was decided
2. [Solution design](docs/02-solution-design.md): choices, trade-offs and limits
3. [Rollout plan](docs/03-rollout-plan.md): pilot stages and go/no-go checks
4. [Runbook](docs/04-runbook.md): running it and fixing it
5. [Handover](docs/05-handover.md): what the customer owns afterwards
6. [Demo script](docs/06-demo-script.md): a five-minute walkthrough
7. [CI/CD](docs/07-ci-cd.md): tests, evals and deploys with GitHub Actions

## Where the curriculum shows up

| Used here | Lesson |
|---|---|
| Choosing one database first | [Choosing a database](../Databases/01-choosing-a-database/README.md) |
| Safe retries | [PostgreSQL idempotency](../Databases/02-postgresql/README.md) |
| Validated requests | [Input validation](../Backend/18-input-validation/README.md) |
| Finding the right policy | [RAG pipelines](../LLM/13-rag-pipelines/README.md) |
| Human approval and safe failure | [Guardrails](../LLM/23-guardrails/README.md) |
| Tuned and held-out scoring | [Evals](../LLM/24-evals/README.md) |
| Swappable drafters | [Strategy pattern](../System-Design-Engineer/LLD/16-strategy/README.md) |
