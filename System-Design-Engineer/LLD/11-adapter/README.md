# Adapter

[Back to LLD](../README.md) · [Runnable example](adapter.py)

## Concept

An adapter translates one interface or data representation into the contract a caller expects. It lets an existing component participate without changing that component or spreading conversion rules through callers. The adapter can convert names, units, error types, request shapes, or protocol details, but should preserve the underlying operation's meaning.

## When it helps

Use an adapter at an integration boundary when a provider, legacy API, or library does not match the application's domain interface. It is particularly useful when multiple providers should be interchangeable. If the interfaces already agree, an adapter adds a layer without a benefit; if the goal is to simplify a complex subsystem, a facade is a different pattern.

## Design decisions and trade-offs

Keep translation close to the external boundary and expose domain-shaped inputs and outputs to the rest of the application. Decide how to map missing fields, units, pagination, timeouts, and provider-specific errors. Preserve diagnostic context while avoiding leakage of unstable provider details into callers. Test contract compatibility against representative responses and failures.

## Failure modes

Dropping an error code or converting it into a generic success can make recovery impossible. Inconsistent unit or null-value mapping can silently corrupt data. An adapter that accumulates caching, retries, and business rules becomes a second service layer, while provider-specific types leaking past it defeat the boundary.

## Example: model providers

Two model providers return different response shapes and represent token usage differently. Each adapter accepts the application's `GenerateRequest`, calls its provider, converts the result into a common response, and maps provider errors into a small domain error set while retaining request identifiers for diagnostics.

## Practice prompts

Design adapters for two fictional model APIs with different streaming formats and error types. Which details belong in the common contract, and how will a caller distinguish a timeout from an invalid request?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/adapter). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
