# ORM and Migrations

[Back to Backend](../README.md)

## What it is

An object-relational mapper maps application objects to relational records and helps express queries in application-language terms. A migration is a versioned, ordered change to database schema or data. They solve related but distinct problems: mapping code to stored data and evolving that data structure safely over time.

## How it works

The ORM translates object operations and queries into database work, while a migration records a transition from one schema state to another. Deployments apply migrations in a controlled order so running code and schema stay compatible. Safer changes often use expand-and-contract: add compatible structure, deploy code, migrate data, then remove obsolete structure later.

## Why and when to use it

An ORM can improve productivity, reduce mapping boilerplate, and provide portability for ordinary operations. It can hide expensive queries or make database-specific behavior harder to see. Migrations make history reproducible, but large rewrites or incompatible changes can lock tables and complicate rolling deploys. Inspect generated queries and production-scale migration plans.

## Common failure modes

Failures include N-plus-one queries, editing old migrations after they have been applied, and deploying code that expects a column before migration finishes. A migration may work on an empty test database but time out on production-sized data. Rollback is not always safe after data has been transformed or discarded.

## Study Session API scenario

The Study Session API adds a visibility choice to existing records. An ORM maps each session while a migration adds the field with a compatible default before new code depends on it. The neighboring example uses only standard-library SQLite to demonstrate mapping and an in-memory schema change, not a third-party ORM.

## Practice steps

1. Map one session object to persisted columns and identify database constraints.
2. Plan a compatible field addition while old application instances still run.
3. Find a query that could become N-plus-one and decide how to verify it.
4. Run the example and explain how its schema version advances.

## Offline teaching example

Read this guide, then run the neighboring [orm_and_migrations.py](orm_and_migrations.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
