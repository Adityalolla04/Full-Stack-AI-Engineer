# HLD

High-level design describes how a service is assembled and how it behaves as traffic, data, and failures grow. Start with the system's users and guarantees, trace the main request and data flows, and then choose components that meet those needs. A design should make its assumptions visible: expected load, latency goals, consistency requirements, availability targets, and operational limits.

The concepts below cover capacity and traffic distribution, data placement and consistency, asynchronous communication, service boundaries, and common resilience patterns. They are tools for answering specific constraints, not a checklist of components that every design must contain. For each one, the topic page explains the trade-offs and failure behavior, links a small synthetic simulation, and offers prompts to apply the idea to a concrete system.

## Concept index

1. [Scalability](01-scalability/README.md)
2. [Load Balancing](02-load-balancing/README.md)
3. [Caching](03-caching/README.md)
4. [CDN](04-cdn/README.md)
5. [Database Sharding](05-database-sharding/README.md)
6. [Replication](06-replication/README.md)
7. [Consistent Hashing](07-consistent-hashing/README.md)
8. [CAP Theorem](08-cap-theorem/README.md)
9. [PACELC](09-pacelc/README.md)
10. [Consistency Models](10-consistency-models/README.md)
11. [Kafka and Pub Sub](11-kafka-and-pub-sub/README.md)
12. [Event Driven Architecture](12-event-driven-architecture/README.md)
13. [Microservices](13-microservices/README.md)
14. [API Gateway](14-api-gateway/README.md)
15. [Rate Limiter Design](15-rate-limiter-design/README.md)
16. [Bloom Filter](16-bloom-filter/README.md)
17. [Circuit Breaker](17-circuit-breaker/README.md)
18. [Saga Pattern](18-saga-pattern/README.md)
19. [Blob Storage](19-blob-storage/README.md)
20. [Back of Envelope Estimation](20-back-of-envelope-estimation/README.md)

## How to study

Begin with the requirement most likely to shape the architecture, such as a strict read-after-write guarantee or a bursty ingestion workload. Run the adjacent example to see a small synthetic case, then use the README prompts to test how your choices affect the request path. When comparing alternatives, state the expected benefit, the new operational cost, and what the system does when a dependency or region is unavailable.
