# State

[Back to LLD](../README.md) · [Runnable example](state.py)

## Concept

The State pattern represents an object's lifecycle explicitly so permitted behavior depends on its current state. A state machine names states and transitions, then accepts or rejects each transition according to defined rules. State may be represented by an enum and transition table or by state objects when behavior differs substantially between states.

## When it helps

Use an explicit state model when an entity has meaningful stages, allowed transitions, and different behavior at each stage. It helps make lifecycle rules testable and prevents arbitrary status updates. A few independent flags do not necessarily need a state pattern; combine them only when their valid combinations and transitions are part of the domain.

## Design decisions and trade-offs

List states, transition triggers, guards, side effects, and terminal or retryable states. Decide whether transitions are centralized in a state machine or delegated to state-specific objects. Persist state changes atomically with the effects they represent, and distinguish a domain state from a display label. Include actor, timestamp, and reason when auditability matters.

## Failure modes

Arbitrary strings or independent booleans permit impossible combinations, such as a job being both running and cancelled. Repeated or out-of-order events may reapply a transition unless guarded by version or idempotency checks. Side effects performed before persistence can leave state inconsistent after a crash.

## Example: ingestion job lifecycle

An ingestion job moves from queued to running and then to succeeded or failed. A failed job may be retried, but a succeeded job cannot transition back to running without an explicit reprocessing operation. Cancellation is allowed while queued and may be cooperative while running; each transition records a version so stale worker updates are rejected.

## Practice prompts

Draw a state machine for ingestion with queued, running, failed, succeeded, and cancelled states. Which transitions are legal after a retry request, and how should a stale worker update be handled?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/state). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
