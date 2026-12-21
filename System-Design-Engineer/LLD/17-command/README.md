# Command

[Back to LLD](../README.md) · [Runnable example](command.py)

## Concept

A command represents a requested action as data plus the behavior or handler that executes it. Keeping the request separate from execution lets the system queue, log, authorize, retry, or schedule it. A command often carries an identifier and the minimum inputs needed to perform one operation.

## When it helps

Use commands for deferred work, audit trails, user actions, or operations that need a consistent dispatch mechanism. They are useful when execution may happen later or in another process. A direct method call is clearer for simple synchronous behavior, and representing an action as an object does not automatically make it reversible.

## Design decisions and trade-offs

Define command fields, versioning, authorization context, handler ownership, and delivery semantics. If commands are retried, make effects idempotent or attach a deduplication key. Undo requires a compensating command or stored prior state; it is not guaranteed by the pattern. Durable queues add replay and monitoring needs, while in-process commands are easier but disappear on process failure.

## Failure modes

Retries can apply an effect twice if the command is not idempotent. Persisting a live request or object reference makes replay fragile and may retain sensitive data. A command with too many unrelated fields can become a generic workflow payload, and a handler that silently ignores unsupported versions can corrupt behavior.

## Example: reindex document

A `ReindexDocument` command carries a document ID, desired index version, and command ID rather than a browser request object. A worker checks that the command has not already been applied, loads current document metadata, and indexes the latest version. Replaying a timed-out command is therefore safe and does not rely on stale request data.

## Practice prompts

Define commands for creating and cancelling a study task. Which command fields are required for later execution, what action is idempotent, and how would an undo differ from retrying the original command?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/command). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
