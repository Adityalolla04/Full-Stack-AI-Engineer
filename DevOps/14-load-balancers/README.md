# Load Balancers

[Back to DevOps](../README.md) · [Offline Python example](load_balancers.py)

## In plain language

A load balancer directs incoming requests among multiple service instances. Depending on the layer and product, it may route by network connection, protocol, hostname, path, or application state. Health checks help it avoid sending new traffic to an instance that is not ready.

## How it works and where it helps

The balancer maintains a set of destinations and a selection policy such as round robin or least connections. It may terminate TLS, preserve client information, enforce connection limits, or distribute traffic across zones. A service can use a load balancer to spread demand and to continue serving when an individual instance becomes unhealthy.

Balancing is useful when a single instance cannot meet availability or capacity needs. It does not itself make the application stateless, replicate a database, or ensure that every destination is equivalent. Session affinity can help legacy applications but reduces distribution flexibility.

## Trade-offs and failure modes

A health check that is too shallow can route traffic to a broken application; one that is too strict can remove healthy but busy instances. Uneven connections, long-lived sessions, or inconsistent data can undermine round-robin assumptions. The balancer itself can be a failure point unless its availability is designed and monitored. Capacity must include the balancer and its limits, not just the backends.

## Practice

1. Trace a request through a balancer and one backend, then explain how a failed backend is excluded.
2. Compare round-robin selection with least-connections and identify the assumptions behind each.
3. Run the adjacent simulation with one backend unhealthy and observe the destination sequence.
4. Choose a health check that verifies service readiness without causing unnecessary churn.

## Offline example

The [Python simulation](load_balancers.py) makes in-memory routing decisions using a fake backend list. It sends no traffic, runs no listener, and performs no health checks against real systems.
