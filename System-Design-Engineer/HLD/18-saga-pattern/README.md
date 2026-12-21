# Saga Pattern

[Back to HLD](../README.md) · [Runnable example](saga_pattern.py)

## Concept

A saga coordinates a business operation that spans services, where each service commits its own local transaction. If a later step fails, the workflow may run compensating actions to counter earlier effects. A compensation is a new domain operation, not a rollback of the original transaction, and it may itself fail or require retry.

## When it helps

Use a saga when an operation must span independently owned data stores and a single distributed transaction is unavailable, undesirable, or too costly. It fits workflows with meaningful recovery actions, such as reservations and payments. If the steps can live in one database transaction, a saga adds unnecessary states and failure paths.

## Design decisions and trade-offs

Choose orchestration, where a coordinator records and advances steps, or choreography, where services react to events. Track a durable workflow state, step identity, retry policy, timeout, and compensation for each effect. Idempotency keys protect against repeated commands. Define which actions are reversible, which require manual repair, and what users see while the workflow is in progress.

## Failure modes

Compensation can fail after a partial external side effect, and repeating a payment or reservation without idempotency can duplicate it. Delayed or reordered events may move the workflow into an invalid state. A coordinator crash must not lose progress, and a workflow that remains stuck needs alerts and an operational recovery path.

## Example: course enrollment and payment

Enrollment first reserves a seat, then charges the learner, then confirms access. If payment is declined, the saga releases the reservation. If the payment provider times out after charging, the workflow queries or retries with the same idempotency key before deciding whether to compensate, avoiding both a duplicate charge and an unearned enrollment.

## Practice prompts

Map the durable states and compensation for reservation, payment, and access provisioning. What if the payment response is lost after the charge succeeds, and which actions require an idempotency key or human repair?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/saga-pattern). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
