# Kafka and Pub Sub

[Back to HLD](../README.md) · [Runnable example](kafka_and_pub_sub.py)

## Concept

Publish/subscribe separates event producers from the consumers that react to those events. Kafka implements this with a durable, append-only log split into partitions. Producers append records; consumers track offsets and can resume or replay records while they remain within the retention window. A consumer group divides partitions among its members so that each partition is normally processed by one member in that group at a time.

## When it helps

Use a log when several independent consumers need the same event stream, when temporary consumer downtime must not lose events, or when replay is useful for rebuilding a derived view. It is less suitable than a direct request when the caller needs an immediate answer or a synchronous validation result. Partition count bounds parallelism within a group.

## Design decisions and trade-offs

Choose a topic, event key, partition count, retention period, replication and acknowledgment settings, and consumer offset policy. Records with the same key stay ordered within one partition, not across the whole topic. At-least-once delivery is common, so consumers should make effects idempotent or deduplicate by event ID. More partitions raise throughput potential but increase broker and rebalancing overhead.

## Failure modes

Slow consumers accumulate lag and may exceed retention before catching up. Rebalances can interrupt processing, and a poison record can repeatedly stop a partition. Producer retries can create duplicates; changing partition counts can alter key placement; and “exactly once” transport guarantees do not make an external database side effect atomic with offset commits.

## Example: document ingestion

An upload event keyed by document ID is consumed independently by an indexer and an analytics job. The indexer commits its offset only after its database update is durable and uses the event ID to make retries safe. The analytics consumer can replay retained events to rebuild a report without asking the upload service to resend them.

## Practice prompts

Choose the partition key, retention period, offset-commit point, and duplicate-handling rule for document ingestion. What happens when indexing is slower than uploads, and how would a new consumer rebuild its view?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/pub-sub). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
