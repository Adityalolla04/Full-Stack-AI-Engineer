# Observer

[Back to LLD](../README.md) · [Runnable example](observer.py)

## Concept

Observer defines a subject that notifies registered listeners when a relevant state change or event occurs. The subject knows the listener contract but need not know each listener's implementation. Notification can be synchronous within one process or asynchronous through a message broker; those choices have different delivery and failure guarantees.

## When it helps

Use observer when multiple interested components should react to a change without making the source call each one directly. It suits UI updates, in-process lifecycle notifications, and domain events. If every listener must participate in one atomic operation, asynchronous observers are not a substitute for a transaction or explicit orchestration.

## Design decisions and trade-offs

Specify how subscriptions are created and removed, what data the event carries, whether ordering matters, and how listener failures are isolated. Prefer immutable event payloads so one listener cannot mutate what another sees. Synchronous dispatch gives immediate results but couples latency and errors; asynchronous dispatch decouples work but requires durable delivery, retries, and idempotent handlers.

## Failure modes

Forgotten unsubscription leaks listeners and can retain objects. A slow synchronous listener delays every publisher, and one exception may prevent later listeners from running. Asynchronous events can be duplicated or arrive late; weak payload contracts and hidden subscriptions make it unclear which effects follow from a state change.

## Example: task completion

When an ingestion task completes, a progress view updates and an audit recorder stores the outcome. Both subscribe to an immutable completion event. For an in-process observer, subscription lifetime is tied to the view; for durable audit delivery, the event is persisted and retried independently so a temporary listener outage does not lose the record.

## Practice prompts

Design task-completion notifications for a view, audit recorder, and email sender. Which listeners can be synchronous, how does a listener unsubscribe, and what delivery guarantee does each listener require?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/observer). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
