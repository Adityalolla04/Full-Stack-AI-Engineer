# Decorator

[Back to LLD](../README.md) · [Runnable example](decorator.py)

## Concept

A decorator wraps an object that satisfies a contract and adds behavior while exposing that same contract. Multiple decorators can be composed around a core implementation, so concerns such as timing, logging, caching, or authorization can be layered without changing the wrapped class.

## When it helps

Use decorators when behavior should be combined around an operation and callers should continue using the same interface. They can avoid inheritance combinations such as “cached-and-logged-and-retried client.” A decorator is less appropriate when the behavior changes the public contract or when a single explicit coordinator is easier to understand.

## Design decisions and trade-offs

Keep the wrapper substitutable for the component and define how it handles return values, exceptions, and lifecycle methods. Order matters: timing outside a cache measures every lookup, while timing inside measures only cache misses that reach the underlying operation. Name the composition in one place so operators and tests can understand the effective behavior.

## Failure modes

Wrappers can accidentally alter exception semantics, swallow cancellation, or omit part of the wrapped interface. A cache placed outside authorization may return data without checking current access; a retry decorator may repeat a non-idempotent operation. Deep stacks make call order and telemetry difficult to trace.

## Example: document retrieval client

A retrieval client is wrapped with authorization, then caching, then timing. The chosen order ensures authorization runs on every request while timing includes both cache hits and misses. If timing should measure only remote search latency, it belongs closer to the underlying client instead.

## Practice prompts

Draw the order of logging, caching, timing, and authorization wrappers for a document client. For each ordering, say which calls are counted and whether a cached result can bypass a permission check.

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/decorator). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
