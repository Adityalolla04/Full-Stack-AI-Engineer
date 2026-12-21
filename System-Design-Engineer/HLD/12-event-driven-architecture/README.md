# Event Driven Architecture

[Back to HLD](../README.md) · [Runnable example](event_driven_architecture.py)

## Concept

Event-driven architecture communicates changes through events that describe facts that have already happened, such as `DocumentUploaded` or `PaymentCaptured`. Producers publish those facts without needing to know every consumer. Consumers update their own state or trigger further work, which makes the workflow asynchronous and can reduce direct service coupling.

## When it helps

Use events when multiple parts of a system need to react independently, when work can complete later, or when a producer should not synchronously depend on downstream availability. A command asks a particular owner to do something; an event reports an outcome. Keeping that distinction clear prevents a fact stream from becoming an undocumented remote-control API.

## Design decisions and trade-offs

Define event ownership, stable identifiers, schema evolution rules, delivery expectations, and how consumers observe and recover from lag. An outbox can ensure a database change and its event are eventually published together. Choreography lets consumers react independently but can obscure the full workflow; orchestration makes steps visible but introduces a coordinator. Events usually imply eventual consistency between services.

## Failure modes

Undocumented chains make it difficult to know which consumer controls a business outcome. Duplicate delivery, schema drift, dead-lettered messages, and ordering changes can produce stale or inconsistent views. If the event is written separately from the source transaction, either the state change or notification may be lost. Missing correlation IDs and lag metrics make a broken flow hard to diagnose.

## Example: search readiness

The document service commits an upload and records an outbox event in the same transaction. A publisher sends it to the event stream; the indexer parses and indexes the document, then emits `IndexingCompleted`. Search becomes available after that event, and a notification consumer updates the user's activity view without blocking the upload response.

## Practice prompts

Draw the upload-to-search flow, distinguishing commands from facts at each boundary. How will consumers retry or quarantine invalid events, evolve schemas, and expose an indexing delay to the user?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/event-driven-architecture). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
