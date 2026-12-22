# 4. Runbook

Run commands from `Capstone-Project` using the Python in `.venv`.

## Daily check

| Look at | Healthy |
|---|---|
| `http://127.0.0.1:8000/health` | `"status": "ok"` and the right customer listed |
| Numbers at the top of the screen | No "failed to send" |
| Top of the queue | No urgent request waiting |

## Problems

**The app will not start.** Read the last line of the error. It normally names the setting in `config.yaml` that is wrong.

**A reply failed to send.** Check that `WEBHOOK_URL` is reachable. Then find the request at `/docs` with `GET /api/{customer}/requests?status=approved` and call `POST /api/{customer}/requests/{id}/retry`. If the app stopped while sending, first check that the customer's system did not already receive it. The `request_id` in the message identifies it.

**Drafts say "Claude was unavailable".** The queue still works with quoted policies. Check the API key, the account's limits and the network. To stop trying, set `DRAFTER=offline` and restart.

**An answer is wrong or out of date.** Correct the file in `policies/`, run the evals and restart. Requests already in the queue keep their old draft, so review those by hand.

**An urgent message was missed.** Handle the message first. Then add its wording to `urgent_phrases` and to `evals.jsonl`, tell the customer's safety owner, and look for similar wording.

## Change a customer pack

1. Edit `config.yaml` or `policies/`.
2. Run `python -m evals.run_evals --customer <id>`. It must finish without a FAIL.
3. Restart the app. Settings are read only at startup.

Do not tune on `evals_holdout.jsonl`. Once you do, it stops being an honest measure and needs new questions.

## Back up

Everything is in `data/`: `frontdesk.sqlite3` holds the requests and `outbox.jsonl` holds replies when no webhook is set. Stop the app, copy the folder, start it again. It contains contact details, so protect the copy.
