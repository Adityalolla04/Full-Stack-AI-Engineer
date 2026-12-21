# Rate Limiter Design

[Back to HLD](../README.md) · [Runnable example](rate_limiter_design.py)

## Concept

A rate limiter decides whether a request may proceed based on a quota over time. It can protect a service from accidental bursts, abusive clients, or disproportionate tenant usage. Policies may be keyed by user, tenant, API operation, or source address; one global request limit rarely reflects the actual cost of different operations.

## When it helps

Use a limiter to bound resource consumption, enforce contractual quotas, or provide fair sharing during overload. A fixed window is easy to implement but allows a burst at the boundary. Sliding windows smooth that boundary at added state or computation. A token bucket allows configured bursts while bounding the long-term average; a leaky bucket emits at a steadier rate.

## Design decisions and trade-offs

Set the key, capacity, refill rate, cost per operation, and whether the policy is local or shared across replicas. A distributed limiter needs atomic updates or carefully bounded approximation; local counters are fast but multiply the effective quota by the number of servers. Define response headers, retry guidance, and fail-open versus fail-closed behavior based on whether overload or false rejection is more costly.

## Failure modes

Race conditions can admit more requests than a limit, and per-instance counters can over-allow after scaling out. A limiter store outage may reject healthy traffic or admit an uncontrolled burst depending on policy. Incorrect keys let clients evade quotas, while coarse limits can penalize tenants whose operations are cheap and allow one costly endpoint to exhaust shared resources.

## Example: answer generation quotas

A token bucket gives each tenant a sustained answer-generation budget and a small burst allowance. The limiter charges more tokens for a request that processes many documents. An atomic shared store keeps the quota consistent across API replicas; if that store is unavailable, the service applies a conservative local emergency limit and reports the degraded policy.

## Practice prompts

Set per-user and per-tenant limits for cheap reads and expensive answer generation. Compare token-bucket behavior with a fixed window at a boundary burst, and decide what clients see when the shared limiter store is unavailable.

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/rate-limiting). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
