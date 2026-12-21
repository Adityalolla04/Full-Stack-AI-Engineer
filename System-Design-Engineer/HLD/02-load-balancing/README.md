# Load Balancing

[Back to HLD](../README.md) · [Runnable example](load_balancing.py)

## Concept

A load balancer distributes incoming connections or requests across a pool of backends. It can choose a destination using round robin, observed connection counts, weights, or a hash of a stable key. Health checks and routing policy determine which backends are eligible; balancing is effective only when the destinations can actually handle the work independently.

## When it helps

Use load balancing to spread traffic over application replicas, remove unhealthy instances from service, and direct traffic during deployments or across zones. Round robin is simple when requests have similar cost. Least-connections can help with long-lived or uneven-duration work, while key-based routing is useful when requests benefit from locality or session affinity.

## Design decisions and trade-offs

Decide whether balancing occurs at the network, transport, or application layer; where health is checked; how quickly an unhealthy target is withdrawn; and whether client identity must be preserved. Sticky sessions simplify local state but constrain rebalancing and failover. Least-connections needs accurate, timely observations, and request-count policies can be misleading when operations vary greatly in cost. The balancer itself needs redundancy and a safe configuration rollout.

## Failure modes

Health checks that test only process liveness can send requests to an instance whose database dependency is unusable. Slow checks can leave dead targets in rotation; overly sensitive checks can eject healthy targets during a brief pause. Uneven request cost, persistent connections, or skewed hash keys can overload a backend despite apparently even request counts.

## Example: an answer API

Three stateless answer API instances receive requests through a redundant load-balancer tier. Short requests use weighted round robin, and readiness checks confirm that each instance can reach its required dependencies. WebSocket connections remain attached to one instance, so deployments drain existing sessions gradually rather than abruptly terminating them.

## Practice prompts

Compare round robin, least-connections, and client-key hashing for short API calls and long-lived WebSockets. What should the health check test, and how should traffic behave if one zone becomes unreachable?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/load-balancers). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
