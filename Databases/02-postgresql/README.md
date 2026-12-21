# PostgreSQL

## In simple words

PostgreSQL is the transactional home for facts that must remain consistent together. In this example, creating an order, its line items, and its payment record belongs in a relational database with constraints that reject invalid states.

## Why this database

Checkout updates several related records and must not leave a half-created order when payment fails. A relational schema gives the demo foreign keys, uniqueness, check constraints, and explicit transactions. The example uses PostgreSQL because the existing SQL lessons and setup already teach the query language and relational foundations; it links to those lessons rather than repeating their full theory.

## Data model

The lesson owns a `lesson_02` schema inside the demo-only `food_delivery_demo` database. It creates `users`, `orders`, `order_items`, and `payments`. Orders reference a user and have a unique idempotency key. Items reference an order and require positive quantities and non-negative prices. Payments reference one order and have their own idempotency key and constrained status.

The script resets only `lesson_02`, never the whole database. It inserts synthetic Dallas customers and the fictional restaurant/order data from `common/seed_data.py`. A separate generated set of synthetic orders is used to make the index-plan comparison meaningful.

## Walkthrough

Start the `postgres` Compose profile from the `Databases` folder, then run `python 02-postgresql/postgresql.py`. The script first checks that the configured database is exactly `food_delivery_demo`; it refuses to drop its lesson schema in any other database.

The checkout demonstration inserts an order and item, then records an authorized synthetic payment. It retries the same order idempotency key and retrieves the original order instead of creating a duplicate. Next, a deliberately simulated payment decline raises an expected local exception inside a transaction. The script confirms that the order created in that transaction was rolled back.

Finally, the script loads 100,000 generated order rows, runs `ANALYZE`, and prints PostgreSQL's actual `EXPLAIN ANALYZE` plans before and after creating a composite index on `(user_id, created_at DESC)`. The elapsed values in those plans are measured on your machine and are not expected to match anyone else's. The planner may choose different plan details depending on hardware, statistics, and database version.

## Common mistakes

Treating a sequence of separate statements as one atomic checkout, trusting application checks instead of database constraints, and retrying writes without an idempotency key can create inconsistent or duplicated orders. An index is not automatically beneficial: it consumes storage and adds work to writes, and the planner may correctly prefer a sequential scan for a small or unselective query.

## When NOT to use it

Do not force rapidly changing, deeply nested catalogue documents or high-volume time-series access into relational tables if the queries and update patterns make that model operationally awkward. PostgreSQL may still be sufficient, especially at modest scale; compare a specialized store only when a concrete workload requires it. This track uses PostgreSQL as the source of truth for order and payment transactions.

## Practice (3 tasks)

1. Add a check constraint for non-empty restaurant IDs and verify PostgreSQL rejects an invalid insert.
2. Change the checkout simulation so a failure happens after the order item is inserted; verify the entire transaction rolls back.
3. Change the index query and compare `EXPLAIN ANALYZE` before and after an index that matches the actual filter and sort.

## Recall check (3 questions)

1. What does the unique idempotency key protect against when a client retries a checkout?
2. Which database guarantees ensure the order, item, and payment rows do not partially commit?
3. Why can an index fail to improve a query even when the query filters on an indexed column?

## Related lessons in this repo

- [SQL relational basics](../../SQL/01-relational-basics-and-data-types/README.md), [constraints](../../SQL/07-keys-constraints-and-normalization/README.md), [transactions](../../SQL/08-transactions-isolation-and-locks/README.md), and [query plans](../../SQL/09-indexes-and-query-plans/README.md) provide the SQL foundations.
- [Backend: SQL vs NoSQL](../../Backend/06-sql-vs-nosql/README.md) and [database indexing](../../Backend/07-database-indexing/README.md) cover related backend topics.
- [HLD: event-driven architecture](../../System-Design-Engineer/HLD/12-event-driven-architecture/README.md) connects transactions with reliable event publication.

## References

- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [PostgreSQL indexes](https://www.postgresql.org/docs/current/indexes.html)
- [PostgreSQL `EXPLAIN`](https://www.postgresql.org/docs/current/sql-explain.html)
- [Psycopg 3 documentation](https://www.psycopg.org/psycopg3/docs/)
