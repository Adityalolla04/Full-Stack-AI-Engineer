# Backend

This curriculum restores the original 20 backend concepts as Python-only lessons. Each topic has a substantial guide and one runnable teaching script using fake data and only the Python standard library. The scripts run offline, make no external service calls, and do not write persistent data.

These small examples are learning models, not production frameworks or deployment recipes. This is especially important for authentication, OAuth, and uploads: examples do not implement production security controls. Use maintained standards-compliant libraries, trusted identity providers, and reviewed infrastructure for real systems.

## Concept index

1. [REST APIs](01-rest-apis/README.md)
2. [HTTP and Status Codes](02-http-and-status-codes/README.md)
3. [Authentication with JWT](03-authentication-with-jwt/README.md)
4. [OAuth 2.0](04-oauth-2-0/README.md)
5. [Sessions and Cookies](05-sessions-and-cookies/README.md)
6. [SQL vs NoSQL](06-sql-vs-nosql/README.md)
7. [Database Indexing](07-database-indexing/README.md)
8. [Transactions and ACID](08-transactions-and-acid/README.md)
9. [ORM and Migrations](09-orm-and-migrations/README.md)
10. [Caching with Redis](10-caching-with-redis/README.md)
11. [Message Queues](11-message-queues/README.md)
12. [Rate Limiting](12-rate-limiting/README.md)
13. [WebSockets](13-websockets/README.md)
14. [Background Jobs](14-background-jobs/README.md)
15. [File Uploads to S3](15-file-uploads-to-s3/README.md)
16. [Pagination](16-pagination/README.md)
17. [API Versioning](17-api-versioning/README.md)
18. [Input Validation](18-input-validation/README.md)
19. [Logging and Monitoring](19-logging-and-monitoring/README.md)
20. [Unit and Integration Tests](20-unit-and-integration-tests/README.md)

## How to study

Read a guide, explain the idea in your own words, and run its neighboring Python example. Each guide includes practice steps for adapting the concept to the Study Session API. No practice directories are included; keep personal experiments in your own workspace.

Every example is finite and uses in-memory fake state only. Rerunning it starts clean and cannot contact a database, cache, queue, browser, cloud bucket, or other service.
