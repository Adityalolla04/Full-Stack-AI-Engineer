# Database Indexing

[Back to Backend](../README.md)

## What it is

An index is an auxiliary data structure that helps a database find rows without scanning every row in a table. Ordered indexes can support equality lookups, ranges, and sorting. An index is separate from logical table data and must be maintained as rows are added, changed, or removed.

## How it works

For an indexed filter, the database can navigate the index to find matching row references and fetch the needed data. A composite index stores values in a particular column order, so its usefulness depends on query predicates and sorting. The query planner estimates alternatives; an index existing does not guarantee that the planner will use it.

## Why and when to use it

Indexes can reduce lookup work, especially for selective queries on large tables, but consume storage and add write work. Too many indexes slow inserts and updates, increase backup size, and add maintenance. A table scan may be cheaper for a small table or a query returning most rows. Measure with realistic data and inspect query plans.

## Common failure modes

Teams often index every field, overlook composite-column order, or assume an index guarantees speed. Low-selectivity fields may provide little benefit, and stale statistics can lead to a poor plan. Diagnose the actual filter, sort, result size, and execution plan before changing schema or query shape.

## Study Session API scenario

A Study Session dashboard retrieves one learner?s sessions ordered by start time. A combined learner-and-time index may help that query, while an index on rarely used notes may only raise write cost. The team checks the database plan and measures reads and creation before and after the change. The neighboring script simulates a scan and sorted lookup; it is not a production benchmark.

## Practice steps

1. Describe the dashboard filter and ordering.
2. Propose a single-field and composite index, including column order and rationale.
3. List the storage and write costs to measure after adding an index.
4. Run the simulation and explain why it cannot predict a production query plan.

## Offline teaching example

Read this guide, then run the neighboring [database_indexing.py](database_indexing.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
