# API Gateway

[Back to HLD](../README.md) · [Runnable example](api_gateway.py)

## Concept

An API gateway is a managed entry point between clients and backend services. It can route requests, terminate client connections, enforce shared edge policies, and translate between external and internal API shapes. Unlike a business service, the gateway should handle cross-cutting request concerns and dispatch work rather than own the domain's source of truth.

## When it helps

Use a gateway when clients need one stable public endpoint over several services, when routing and protocol concerns should be centralized, or when edge-level limits and authentication checks must be consistent. A small application may be simpler with a reverse proxy or direct service endpoints. The gateway does not replace authorization in the service that owns the resource.

## Design decisions and trade-offs

Choose which responsibilities belong at the edge, what identity context is forwarded, how timeouts and retries are bounded, and whether responses are aggregated. A gateway simplifies clients but becomes a critical dependency and can add latency or a bottleneck. Keep business-specific rules in their owning service, version public contracts deliberately, and make gateway configuration changes observable and reversible.

## Failure modes

Authenticating a user at the gateway does not establish that the user may access a particular document. Blind retries can duplicate non-idempotent operations, and a gateway outage can block every route. Incorrect routing or header forwarding can break services or trust spoofed identity data. Overloaded aggregation can couple unrelated backend failures into one client error.

## Example: learning application API

A browser sends profile and document requests to one gateway. The gateway validates the access token, applies a per-tenant request limit, and routes each path to its service. The document service independently checks the user's permission for the requested document before returning metadata or bytes.

## Practice prompts

Trace an authenticated document request through gateway and service. Which identity and rate-limit checks are shared edge policies, which authorization decision belongs to the service, and how should a timed-out request be handled without duplicating a write?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/api-gateway-pattern). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
