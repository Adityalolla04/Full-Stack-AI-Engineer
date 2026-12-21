# Proxy

[Back to LLD](../README.md) · [Runnable example](proxy.py)

## Concept

A proxy stands in for another object while preserving an interface callers already use. It can control access, defer expensive creation, add remote communication, or cache a result. The proxy mediates a call; it should not change the underlying object's business meaning.

## When it helps

Use a proxy when calls need an access check, a remote boundary, lazy loading, or another controlled mediation step that should be transparent to a caller. Authorization proxies are useful only when their checks remain tied to the current identity and resource. If the goal is to translate an incompatible contract, use an adapter; if the goal is to add stackable behavior, consider a decorator.

## Design decisions and trade-offs

Keep the proxy and real object compatible at the public boundary, and decide which operations are intercepted. Define what happens when authorization, remote transport, or lazy initialization fails. Avoid assuming that a previous permission result remains valid after access changes. For remote proxies, make latency, partial failure, and cancellation visible rather than pretending a network call is local.

## Failure modes

Stale authorization caching can leak revoked content. A remote proxy can mask retries or latency and cause callers to hold local-resource assumptions. Lazy loading may fail after object construction, and a proxy that catches all exceptions can make a dependency outage look like an empty result.

## Example: protected document access

The application requests bytes through a `DocumentReader` proxy. Before fetching the object, the proxy checks the current user's permission for that document, then delegates to the storage client. Denials are explicit authorization errors; permission-service timeouts are not silently treated as permission grants.

## Practice prompts

Design an access-checking proxy for document downloads. How will it handle revoked permissions, permission-service failure, and a storage timeout, and which errors should remain distinguishable to the caller?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/proxy). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
