# Microservices

[Back to HLD](../README.md) · [Runnable example](microservices.py)

## Concept

Microservices organize an application as services with distinct business responsibilities, explicit interfaces, and separately managed data. A service boundary should reflect an area of ownership and change, not merely a noun in the domain model. Independence means a team can deploy and scale a service without requiring a coordinated release of the whole application.

## When it helps

Microservices can help when parts of a product have genuinely different scaling, reliability, security, or release needs, or when clear team ownership can reduce coordination. A modular monolith is usually a better starting point when boundaries are uncertain or operational capacity is limited. Separating a component is valuable only if the independence outweighs the network and operational costs.

## Design decisions and trade-offs

Define service responsibilities, API contracts, data ownership, synchronous versus asynchronous calls, and service-level targets. Avoid sharing one mutable database schema across services; cross-service workflows then need APIs, events, or sagas instead of one local transaction. Add observability, deployment automation, service discovery, secrets handling, and on-call ownership as part of the design rather than later cleanup.

## Failure modes

Fine-grained services create chatty call chains, cascading failures, version coordination, and distributed data consistency problems. A shared database can preserve deployment coupling despite separate processes. Poorly chosen boundaries lead to duplicated business rules, while a lack of tracing makes requests crossing multiple services difficult to debug.

## Example: document assistant

The interactive answer path needs low-latency reads, while document parsing is CPU-intensive and can be retried asynchronously. A document service owns uploaded-file metadata and publishes ingestion jobs; an answer service reads indexed documents through a defined search interface. This split is justified by different scaling and failure behavior, while user identity and authorization remain explicit across the boundary.

## Practice prompts

Compare a modular monolith with separate ingestion and answer services for a small team. Which data belongs to each boundary, what failure occurs if search is unavailable, and what operational capability is needed before deploying them independently?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/microservices-architecture). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
