# Transactions and ACID

[Back to Backend](../README.md)

## What it is

A transaction groups related database operations into one unit. ACID describes goals: atomicity means the unit succeeds or fails together; consistency keeps constraints satisfied; isolation controls interaction between concurrent work; durability means committed changes survive failures according to database guarantees. Actual isolation and durability details vary by engine and configuration.

## How it works

An application begins a transaction, performs reads and writes, then commits or rolls back. Constraints such as uniqueness and foreign keys help enforce valid state, while the engine coordinates concurrency. Boundaries should cover a complete business operation, including checks whose results must remain valid while writes occur.

## Why and when to use it

Transactions simplify correctness when several records must change together, but long-running work can hold locks, increase contention, or retain old data versions. Stronger isolation can reduce anomalies at a throughput cost; weaker isolation may require retries or explicit coordination. A database transaction usually cannot atomically include email, so distributed work needs patterns such as an outbox.

## Common failure modes

A partial update outside a transaction can leave enrollment and capacity inconsistent. Another failure is assuming a pre-transaction check remains true during concurrent requests, or catching an error and committing partial work. Applications must handle deadlocks, serialization retries, and uncertain outcomes after interruptions without duplicating effects.

## Study Session API scenario

When a learner reserves the last Study Session group seat, the API must decrement capacity and create enrollment atomically. If enrollment insertion fails, capacity must remain available; concurrent learners must not both claim the seat. The neighboring script uses a temporary in-memory SQLite database for commit and rollback and affects no file or external service.

## Practice steps

1. Identify the records and constraints in a seat reservation.
2. State what rolls back on failure and which invariant must hold.
3. Consider concurrent learners competing for one seat and select a strategy.
4. Run the SQLite example and observe committed and rolled-back outcomes.

## Offline teaching example

Read this guide, then run the neighboring [transactions_and_acid.py](transactions_and_acid.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
