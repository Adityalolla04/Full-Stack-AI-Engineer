# Databases

This track follows one fictional food-delivery order from discovery to delivery. Aditya is in Dallas and searches for “hyderabadi dum biryani,” compares nearby dishes, places an order, and follows the driver. Restaurants, menu items, orders, locations, and events in the examples are synthetic.

The lessons use Python clients to explore PostgreSQL, MongoDB, Redis, Elasticsearch, and Cassandra. The examples are study material, not a web application. Begin with the first two lessons; later database lessons will be added in order.

## Setup

You need Python 3.11 or newer and Docker Compose. From this folder, copy `.env.example` to `.env`. The example values are for local demos only; do not put real credentials in the repository.

### Windows PowerShell

```powershell
Set-Location Databases
Copy-Item .env.example .env
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python 01-choosing-a-database\choosing_a_database.py
docker compose --profile postgres up -d postgres
python 02-postgresql\postgresql.py
```

### macOS or Linux bash

```bash
cd Databases
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python 01-choosing-a-database/choosing_a_database.py
docker compose --profile postgres up -d postgres
python 02-postgresql/postgresql.py
```

The PostgreSQL service listens only on `127.0.0.1:55432`. Each database has its own Compose profile: `postgres`, `mongodb`, `redis`, `elasticsearch`, and `cassandra`. Start one service with its profile, or all services with `docker compose --profile all up -d`. Stop the local services with `docker compose --profile all down`.

The dependencies in `requirements.txt` are pinned. Later lessons may download model weights when they explicitly ask for them; the first two lessons need no model or external dataset.

## How the stores fit together

The diagram is a target architecture for the complete track, not a claim that all components have been built in the first two lessons.

```mermaid
flowchart LR
    Customer[Customer app] --> LB[Redundant load balancer]
    LB --> API[Food delivery API]
    API --> PG[(PostgreSQL<br/>users, orders, payments, outbox)]
    API --> Mongo[(MongoDB<br/>restaurants and menus)]
    API --> Redis[(Redis<br/>cache, cart, rate limits, live driver location)]
    API --> ES[(Elasticsearch<br/>keyword, geo, and vector search)]
    API --> Cassandra[(Cassandra<br/>order tracking history)]
    PG --> Relay[Outbox relay]
    Relay --> EventLog[(MongoDB event collection)]
    EventLog --> Stream[MongoDB change stream]
    Stream --> Consumer[Idempotent tracking consumer]
    Consumer --> Cassandra
    Driver[Driver app] --> API
```

The load balancer sits between clients and the stateless API instances. Redis is an application data service; it does not distribute incoming requests among API servers. PostgreSQL owns transactional order state, while specialized stores support distinct read and write patterns. The later synchronization lesson demonstrates how an outbox and an idempotent consumer reduce the risk of losing a cross-store update.

## Lessons

1. [Choosing a Database](01-choosing-a-database/README.md)
2. [PostgreSQL](02-postgresql/README.md)
3. [MongoDB](#03-mongodb)
4. [Redis](#04-redis)
5. [Elasticsearch Search](#05-elasticsearch-search)
6. [Elasticsearch Vector Search](#06-elasticsearch-vector-search)
7. [Cassandra](#07-cassandra)
8. [Keeping Stores in Sync](#08-keeping-stores-in-sync)
9. [Failures and Fallbacks](#09-failures-and-fallbacks)
10. [End-to-End Biryani Search](#10-end-to-end-biryani-search)

### 03 MongoDB

The MongoDB lesson will model restaurant menus and nearby restaurants.

### 04 Redis

The Redis lesson will explore cache-aside, carts, rate limits, and live driver locations.

### 05 Elasticsearch Search

The keyword search lesson will cover text analysis, ranking, spelling, synonyms, filters, and distance.

### 06 Elasticsearch Vector Search

The vector lesson will compare keyword, semantic, and hybrid restaurant results.

### 07 Cassandra

The Cassandra lesson will model query-first driver and order tracking history.

### 08 Keeping Stores in Sync

The synchronization lesson will compare unsafe dual writes with an outbox and idempotent change-stream consumer.

### 09 Failures and Fallbacks

The failure lesson will stop local services and observe each documented fallback.

### 10 End-to-End Biryani Search

The final lesson will run the food-search and order-tracking flow across the stores.

## Related lessons elsewhere in this repository

- [SQL](../SQL/README.md) covers relational querying and PostgreSQL foundations.
- [SQL indexes and query plans](../SQL/09-indexes-and-query-plans/README.md) complements the PostgreSQL index comparison.
- [Backend: SQL vs NoSQL](../Backend/06-sql-vs-nosql/README.md) introduces data-model trade-offs.
- [Backend: Redis caching](../Backend/10-caching-with-redis/README.md) introduces cache-aside.
- [LLM: vector databases](../LLM/12-vector-databases/README.md) introduces vector-search concepts.
- [HLD: load balancing](../System-Design-Engineer/HLD/02-load-balancing/README.md), [caching](../System-Design-Engineer/HLD/03-caching/README.md), [sharding](../System-Design-Engineer/HLD/05-database-sharding/README.md), [CAP](../System-Design-Engineer/HLD/08-cap-theorem/README.md), and [event-driven architecture](../System-Design-Engineer/HLD/12-event-driven-architecture/README.md) cover the corresponding system-design questions.

## References

The lesson references use vendor documentation: [PostgreSQL](https://www.postgresql.org/docs/current/), [MongoDB](https://www.mongodb.com/docs/manual/), [Redis](https://redis.io/docs/latest/), [Elasticsearch](https://www.elastic.co/docs), and [Apache Cassandra](https://cassandra.apache.org/doc/latest/).
