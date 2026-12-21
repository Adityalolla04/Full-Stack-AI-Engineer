# Facade

[Back to LLD](../README.md) · [Runnable example](facade.py)

## Concept

A facade offers a smaller, purpose-oriented interface over a subsystem that contains several collaborators. It coordinates an operation on behalf of a caller but can leave parsing, storage, policy, and other responsibilities in their own components. Its value is a clearer entry point, not concealing every behavior in one oversized class.

## When it helps

Use a facade when callers repeatedly need the same multi-step interaction or when a subsystem's internal wiring should not be exposed to a particular client. It is useful for application services and integration boundaries. It is not a replacement for domain ownership, transaction design, or a public API that has distinct use cases.

## Design decisions and trade-offs

Define the coherent operations the facade offers, which collaborators it coordinates, and how partial failures are reported. Keep domain rules in the objects that own them; make the facade's sequencing visible enough to test. A simpler caller interface may create coupling between the facade and several internals, so do not make every internal operation available through it.

## Failure modes

An all-purpose facade accumulates validation, persistence, retries, and business decisions until it becomes a god object. Hiding partial failure can leave callers believing an operation was atomic when only some steps succeeded. A facade that mirrors every subsystem method adds indirection without simplifying actual usage.

## Example: document ingestion

An `IngestDocument` application operation accepts an uploaded document reference, validates it, invokes a parser, chunks extracted text, stores the chunks, and requests indexing. Each collaborator owns its own rule; the facade gives an API endpoint one place to coordinate the workflow and return a clear processing status.

## Practice prompts

Define a small ingestion facade and identify each collaborator it invokes. What response should the facade return if storage succeeds but index publication fails, and which rule belongs outside the facade?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/facade). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
