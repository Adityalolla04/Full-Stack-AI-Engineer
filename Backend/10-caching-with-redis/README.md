# Caching with Redis

[Back to Backend](../README.md)

## What it is

A cache keeps a copy of data that is expensive to calculate or retrieve so later requests can be served faster. Redis is a widely used in-memory data store supporting cache patterns such as key-value lookup, expiration, and counters. A cache is usually an optimization, not the authoritative source of business records.

## How it works

The application chooses a key, checks the cache before querying its source of truth, and loads the authoritative value on a miss. It stores a copy with an expiration and returns the result. Updates need an invalidation or refresh strategy so stale copies do not outlive the product?s tolerance. TTLs, namespaces, and serialization formats shape the cache contract.

## Why and when to use it

Caching can lower latency and reduce repeated work, but adds memory cost, operational dependencies, and temporary inconsistency. Cache-aside is easy to understand yet popular keys can stampede the database when they expire. Define behavior when the cache is unavailable, keep critical data elsewhere, and measure hit rate and tail latency as well as averages.

## Common failure modes

Stale data, keys that omit user or permission context, unbounded key growth, and simultaneous misses are common problems. Caching a private response under a shared key can leak data. Incorrect TTLs can make updates appear lost or force constant reloads. Avoid secrets in cache keys and values and treat serialized content carefully.

## Study Session API scenario

The Study Session overview may be requested repeatedly while a learner navigates. The API can cache a derived summary for a short interval under a key that includes the learner and relevant filters, then invalidate it when that learner changes a session. The source database remains authoritative. The neighboring script models miss, hit, expiry, and invalidation with an in-memory dictionary; it does not connect to Redis.

## Practice steps

1. Choose a derived response that is safe to cache and identify its source of truth.
2. Design a key that separates learners and query parameters without secrets.
3. Set a tolerable stale-data window and describe invalidation.
4. Run the simulation and observe a miss, hit, expiration, and invalidation.

## Offline teaching example

Read this guide, then run the neighboring [caching_with_redis.py](caching_with_redis.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
