# Caching

[Back to HLD](../README.md) · [Runnable example](caching.py)

## Concept

A cache stores a copy of data or a computed result so repeated reads can avoid slower work. A cache hit returns the stored value; a miss fetches or computes it and may populate the cache. Because the cache is not the authority, its design must explain how entries expire, are evicted, and become consistent with the source.

## When it helps

Caching helps when reads repeat, the source is expensive, and the result can tolerate an explicitly defined freshness window. It may reduce database load and tail latency, but it does not repair an inefficient query or an inherently overloaded write path. Measure hit rate and latency by key class; an aggregate hit rate can conceal an uncached hot operation.

## Design decisions and trade-offs

Choose the cache location, key, value, TTL, size limit, and consistency strategy. Cache-aside is simple: the application reads the cache and fills it after a miss, then invalidates or refreshes entries after writes. Write-through and refresh-ahead shift work and consistency complexity elsewhere. Keys must include tenant and authorization-relevant dimensions, and cached values should have bounded size. Stampede protection can coalesce simultaneous misses.

## Failure modes

An incomplete key can leak one user's data to another. Stale values can outlive permission changes; mass expiry can overload the source; and a cache outage can turn every request into a database request. Eviction churn, unbounded objects, and cache/source disagreement are common operational problems. Treat cache failure as a designed path, not an impossible event.

## Example: learner summaries

A study app caches a learner's topic summary using both tenant ID and learner ID in the key. Completing a study session invalidates that learner's summary; if invalidation is missed, a short TTL limits staleness. On cache loss, the service recomputes summaries with concurrency limits rather than letting a burst of identical misses overwhelm the database.

## Practice prompts

Choose the key, TTL, invalidation event, and cache-outage behavior for per-user study summaries. How would the design change if a summary includes permissions that can be revoked immediately?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/what-is-caching). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
