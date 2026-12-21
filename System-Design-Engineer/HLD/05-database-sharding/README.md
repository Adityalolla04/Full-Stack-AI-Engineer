# Database Sharding

[Back to HLD](../README.md) · [Runnable example](database_sharding.py)

## Concept

Sharding partitions a dataset across multiple database nodes so storage and query work can grow beyond one node's practical capacity. Each record maps to a shard through a partition key and routing rule. Unlike replication, which creates copies, sharding assigns different portions of the dataset to different owners.

## When it helps

Consider sharding when measured storage, write throughput, or query load cannot be handled by a single database after simpler tuning and vertical scaling. It is most effective when common operations can route to one shard. If most requests need data across all partitions, the design may trade one bottleneck for frequent fan-out and coordination.

## Design decisions and trade-offs

Select a key based on access patterns, distribution, and growth; choose range, hash, or directory-based placement; and plan migration and rebalancing. Tenant keys make tenant-local access convenient but can make a very large tenant a hot shard. Hashing distributes keys more evenly but makes range scans harder. Cross-shard transactions, uniqueness constraints, backups, and schema changes all need explicit strategies.

## Failure modes

A poor key creates hot partitions or forces broad scatter-gather queries. Adding shards may require expensive data movement and careful dual-read or cutover logic. Routing metadata can become a critical dependency, and uneven growth can exhaust one shard early. Sharding too soon raises operational complexity and can make ordinary product changes harder.

## Example: multi-tenant documents

For a document assistant, tenant-based sharding keeps a tenant's document metadata and common searches together. A directory assigns each tenant to a shard and allows a large tenant to be moved independently; this adds a routing lookup and migration work. If search is global across tenants, a separate search index handles that access pattern rather than asking every database shard to scan.

## Practice prompts

Compare tenant-based, hash-based, and directory-based placement for documents and queries. Which query patterns become cross-shard, how would you detect a hot tenant, and what steps would move that tenant without losing writes?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/sharding). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
