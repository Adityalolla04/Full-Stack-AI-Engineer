# SQL vs NoSQL

[Back to Backend](../README.md)

## What it is

SQL databases organize data in relations with defined columns and use a query language to filter, join, and aggregate it. NoSQL is a broad family including document, key-value, wide-column, and graph databases; these systems do not share one data model or consistency guarantee. Compare concrete workload requirements rather than assuming one category is always faster.

## How it works

A relational model separates entities into tables and relates them with keys, constraints, and transactions. A document model often stores related fields together, making a common read convenient but potentially duplicating data. The application or database then decides how linked information is updated, how consistency is enforced, and which queries are supported.

## Why and when to use it

Relational databases are often a good default when relationships, constraints, and flexible querying are central. Document stores can fit nested records and access patterns that read an aggregate together. Joins and schema changes have costs; duplicated document data complicates updates. Evaluate consistency, query shapes, scale, tooling, backups, and operational expertise with representative data.

## Common failure modes

Choosing based on trend or a single benchmark is a common mistake. A document model gets difficult when frequently updated facts are duplicated, while a relational schema can become awkward if variable records are forced into poorly designed tables. Ignoring restore tests, growth patterns, migration strategy, transactions, and operational skills also creates risk.

## Study Session API scenario

The Study Session API could use relational tables for learners, sessions, and enrollments to enforce ownership and support reports. A document store might suit an independently read session summary with nested notes and a stable aggregate boundary. Compare actual reads, edits, and deletion before choosing. The neighboring script compares a tiny SQLite join with an in-memory document representation; it uses no external database.

## Practice steps

1. List required queries, including ownership checks and aggregate reports.
2. Sketch relational and document representations and identify duplicated facts.
3. Compare title edits, enrollment removal, and a consistency failure in both models.
4. Run the comparison and name the workload assumptions it cannot test.

## Offline teaching example

Read this guide, then run the neighboring [sql_vs_nosql.py](sql_vs_nosql.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
