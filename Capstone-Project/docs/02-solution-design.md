# 2. Solution design

## Shared core, separate customer packs

| In the core (`app/`) | In the pack (`customers/<id>/`) |
|---|---|
| Private number removal, routing, search | Teams, keywords, synonyms |
| Drafting and safe fallback | Greeting, sign-off, policies |
| Review queue, storage, delivery | Urgent phrases, people-only topics, test questions |

The rule: if two customers need different behaviour, first try to express it as a setting. The people-only list started as a clinic need and became a setting that the city office also uses.

## Decisions

| Decision | Why | Change it when |
|---|---|---|
| SQLite | One file and nothing to install; enough for one small office | Several app servers are needed, then PostgreSQL |
| Keyword search (BM25) | Each pack has under 10 policy sections; results are easy to explain | Held-out questions keep missing because of wording, then test embeddings |
| Match on policy headings | Stops coincidental matches on common words | Headings do not describe their content |
| Offline drafts by default | Free, repeatable, and quotes approved wording | Reviewers edit most drafts, then trial Claude mode |
| Fixed urgent wording | Safety text should be approved, not generated | Never, without the customer's approval |
| Contact kept apart from the message | It is needed for the reply but not for drafting | |

## When something fails

| Failure | What happens |
|---|---|
| Claude is down or returns something invalid | The policy is quoted instead, and the reviewer is told |
| Two people approve the same request | The second gets a clear error and nothing is sent twice |
| The customer's system rejects the reply | It is marked failed and can be retried |
| The sender submits the same ticket twice | `external_id` returns the original request |
| The app stops while sending | It is marked failed at restart; check before retrying |
| A typo in `config.yaml` | The app refuses to start and names the setting |

## Known limits

- **There is no login.** It listens on your own computer only. Add the customer's single sign-on before anyone else can reach it.
- **Urgent detection is weak.** It caught 3 of 9 held-out messages and does not alert anyone. Someone must watch the queue.
- **Privacy removal is partial.** It covers email addresses and phone, card and US Social Security numbers. It does not catch names, addresses or health details.
- **Customer separation is in the code, not between servers.** For real use, run one copy per customer and set `CUSTOMERS`.
- **Nothing is deleted automatically.** Agree how long to keep requests.
- **It is not certified** for HIPAA or any other standard. Real patient data needs a legal and security review first.
