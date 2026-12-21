# CDN

[Back to HLD](../README.md) · [Runnable example](cdn.py)

## Concept

A content delivery network (CDN) serves cacheable content from edge locations closer to users instead of sending every request to the origin. On a cache miss the edge retrieves from the origin and may retain the response according to its policy. The cache key and response headers determine which requests share a cached object and for how long.

## When it helps

CDNs are useful for static assets, downloads, media segments, and other content that is large, widely distributed, or expensive to retrieve repeatedly. They reduce origin bandwidth and often improve geographic latency. Dynamic or personalized responses may still benefit from edge routing or compute, but caching them safely requires much stricter key and authorization design.

## Design decisions and trade-offs

Define which paths and methods are cacheable, the cache key dimensions, TTL, stale-serving policy, and invalidation mechanism. Versioned asset URLs make immutable caching predictable; purge-based invalidation is useful when old content must disappear quickly but can be costly or delayed. Origin shielding can reduce duplicate miss traffic. Decide how signed URLs or cookies affect authorization without fragmenting the cache unnecessarily.

## Failure modes

Ignoring query parameters or varying headers can return the wrong representation. Caching a private response under a shared key can expose it publicly. Purge delays leave stale objects available, while origin failure during a cold cache can make content unavailable. A popular object expiring everywhere at once can create a thundering herd at the origin.

## Example: course assets

A course image has a content-hash version in its URL, so the CDN can keep it for a long time without a purge. The first request in a region fetches it from object storage; later requests are served from a nearby edge. A learner-specific progress response bypasses shared caching, while a public course thumbnail uses a public cache key.

## Practice prompts

Draw the request path for the first image fetch and a regional cache hit. How would you release a changed asset, and which response headers or key dimensions prevent private learner data from being shared?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/content-delivery-network-cdn). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
