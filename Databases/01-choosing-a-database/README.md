# Choosing a Database

## In simple words

Choose a database by the questions the application asks and the way its data changes. In the food-delivery example, a payment record needs transactional guarantees; a menu contains nested options; search needs relevance and distance; a driver's newest location is read repeatedly; tracking history is appended over time. Those patterns do not automatically require five databases. Start with the simplest store that satisfies the real workload.

## Why this database

This lesson compares stores rather than teaching one product. PostgreSQL alone is often enough for an early food-delivery service: normalized restaurant and menu tables, transactional order writes, ordinary indexes, and full-text search can support a modest workload. A separate cache, search engine, document store, or wide-column database adds deployment, backups, monitoring, data synchronization, and new failure paths. Add one only when a measured access pattern or product requirement justifies that cost.

## Data model

The shared fixture describes Aditya's Dallas search and three fictional restaurants. Treat restaurant/menu data as a product catalogue, checkout records as transactional facts, search documents as derived data, and driver updates as time-ordered observations. The same restaurant may be represented differently in a catalogue and a search index because each has a different access pattern.

## Walkthrough

Run `choosing_a_database.py` from the `Databases` folder. It prints a small access-pattern map and calculates request rates from explicit assumptions: 10,000 daily users, five searches per user per day, a ten-times peak factor, and 300 active drivers reporting every five seconds. These are planning estimates, not measured production traffic or benchmark timings.

The search example works out to 50,000 searches per day, about 0.58 requests per second averaged over a day, and about 5.79 requests per second at the assumed peak. Three hundred drivers reporting every five seconds produce 60 location updates per second. Those rates alone do not prove that multiple databases are needed; data size, query cost, consistency needs, growth, and operational constraints still matter.

## Common mistakes

Picking a database because it is fashionable, treating all NoSQL databases as interchangeable, and optimizing for hypothetical scale are common mistakes. A cache is not the source of truth for an order, and a search index is normally rebuildable derived data. A design that writes the same fact to several stores must also decide how to recover from partial failure.

## When NOT to use it

Do not add another database merely because a product category appears in the architecture diagram. If PostgreSQL meets the latency, query, growth, and availability requirements, one relational store can reduce operational work and keep transactions straightforward. Revisit that decision when measurements show a specific constraint.

## Practice (3 tasks)

1. Change the daily user count and peak factor in the example, then recalculate average and peak search traffic.
2. For each data type in the food-delivery flow, write its read pattern, write pattern, freshness requirement, and recovery source.
3. Propose a PostgreSQL-only version of the service and name one measured symptom that would justify adding a specialized store.

## Recall check (3 questions)

1. Why might PostgreSQL alone be sufficient for the first version of this service?
2. Which parts of the example are authoritative business facts, and which are derived or short-lived?
3. Why is a traffic estimate not a database benchmark?

## Related lessons in this repo

- [PostgreSQL](../02-postgresql/README.md) introduces the transactional store used at checkout.
- [Backend: SQL vs NoSQL](../../Backend/06-sql-vs-nosql/README.md) compares relational and document data models.
- [Backend: caching with Redis](../../Backend/10-caching-with-redis/README.md) covers a cache-aside pattern.
- [LLM: vector databases](../../LLM/12-vector-databases/README.md) introduces vector retrieval.
- [HLD: load balancing](../../System-Design-Engineer/HLD/02-load-balancing/README.md) explains how client requests reach API instances.

## References

- [PostgreSQL documentation](https://www.postgresql.org/docs/current/)
- [MongoDB manual](https://www.mongodb.com/docs/manual/)
- [Redis documentation](https://redis.io/docs/latest/)
- [Elasticsearch documentation](https://www.elastic.co/docs)
- [Apache Cassandra documentation](https://cassandra.apache.org/doc/latest/)
