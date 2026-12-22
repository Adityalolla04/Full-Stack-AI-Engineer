# 1. Discovery

> The customers are fictional. The answers below are the assumptions this project was built on.

## Questions to ask first

1. Show me the last 20 messages you received. What happened to each one?
2. Who decides which team gets a message?
3. Which answers do people type again and again? Where is the approved wording?
4. Which message would be a disaster to miss?
5. What must software never answer?
6. Where do replies have to end up?
7. What number would make you call this a success?

Watch someone do the work before proposing anything. Real messages show more than a requirements meeting.

## What was decided

| | Clinic | Retailer | City office |
|---|---|---|---|
| Teams | Scheduling, Billing, Records, Nursing | Orders, Returns, Payments | Public Works, Permits, Utilities |
| Must not be missed | Medical emergencies | Dangerous products | Downed lines, gas, flooding |
| Never drafted | Clinical questions | None identified | Tap water problems |
| Default team | Scheduling | Orders | Public Works |

## The same for every customer

- A person approves every reply.
- Every draft shows the policy it came from.
- No matching policy means no draft.

## Success measures

Record the current numbers for two weeks before the pilot. Without them, there is no proof of improvement.

| Measure | Where it comes from |
|---|---|
| Time from message to reply | The customer's existing system, before and after |
| Share of drafts sent unchanged | `/api/{customer}/metrics` |
| Urgent messages missed | Weekly check of all messages by the customer |

## Out of scope for the first version

Automatic sending, reading a mailbox directly, attachments, and languages other than English.
