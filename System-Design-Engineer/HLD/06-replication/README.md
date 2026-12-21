# Replication

[Back to HLD](../README.md) · [Runnable example](replication.py)

## Concept

Replication keeps multiple copies of data or service state on separate nodes. A primary may accept writes and replicate them to followers, or multiple replicas may coordinate writes. Copies can improve read capacity and availability, but they introduce lag, failover, and conflict questions rather than making data automatically current.

## When it helps

Use replication to survive node or zone loss, serve reads closer to users, or increase read throughput. A synchronous acknowledgment waits for selected replicas and can provide stronger durability at additional latency and reduced availability during network trouble. Asynchronous replication returns sooner but allows followers to lag behind committed writes.

## Design decisions and trade-offs

Specify which copies must acknowledge a write, how reads are routed, what freshness guarantees apply, and how a new primary is selected. Read-after-write can be preserved by reading from the leader, tracking a session's commit position, or waiting until a replica catches up. Failover policies must account for split-brain prevention, recovery objectives, and whether acknowledged data could be lost.

## Failure modes

Replica lag can make a just-saved value appear to vanish on a subsequent read. Promoting a stale replica can lose acknowledged writes; promoting two primaries can accept conflicting histories. Replication also propagates accidental deletes and corruption, so it is not a substitute for backups. A replica outage can increase load on the remaining nodes.

## Example: notes and dashboards

A learner saves a note on the primary and receives confirmation once the write is committed. The detail page reads from the primary briefly to guarantee read-after-write; dashboards use asynchronous followers because a few seconds of lag is acceptable. During a zone failure, automatic promotion is permitted only after fencing the old leader to prevent concurrent writes.

## Practice prompts

For a note service, define the write acknowledgment rule, read routing, acceptable replica lag, and recovery point objective. What should a user observe immediately after a save if a follower is behind?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/database-replication). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
