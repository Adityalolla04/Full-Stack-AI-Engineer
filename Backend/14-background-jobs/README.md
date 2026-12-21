# Background Jobs

[Back to Backend](../README.md)

## What it is

A background job is work performed outside the immediate request-response path. Moving slow or deferrable work out of a request lets an API respond sooner and isolates retries from the browser connection. Jobs commonly handle notifications, report generation, media processing, and cleanup, often through a queue and worker.

## How it works

The API records or enqueues a job with enough stable input, then a worker claims it, executes it, and records the result. A job needs an identifier, status, attempt count, and policies for timeout, retry, and permanent failure. Workers should tolerate duplicate execution, and database changes associated with enqueueing need to avoid a gap where data commits but work is lost.

## Why and when to use it

Background work protects request latency and lets teams scale expensive processing separately. It also makes completion eventual, requires status visibility and monitoring, and can leave users unsure whether an action succeeded. Some tasks are small enough to run synchronously; others should not be deferred if the user needs immediate confirmation.

## Common failure modes

A worker can crash after performing an external effect but before recording completion, so retry repeats the effect. Jobs can time out, pile up, execute with stale assumptions, or remain stuck. Infinite retries waste capacity, but early acknowledgment loses work. Use idempotency, bounded retries, timeouts, dead-letter review, and reconciliation.

## Study Session API scenario

Generating a learner?s monthly summary may exceed a normal request duration. The API accepts it and returns a job identifier; a worker prepares it and the learner later checks completion. The worker must tolerate retries without duplicating summaries or notifications. The neighboring script models states and a bounded retry in memory without starting a worker service.

## Practice steps

1. Choose a report or notification task and explain why it belongs in or out of the request path.
2. Define job input, status, timeout, retry limit, and user-visible completion behavior.
3. Identify side effects that must remain safe if a job runs twice.
4. Run the worker simulation and follow a job from enqueue through retry and completion.

## Offline teaching example

Read this guide, then run the neighboring [background_jobs.py](background_jobs.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
