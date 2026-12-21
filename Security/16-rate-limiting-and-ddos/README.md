# Rate Limiting and DDoS Resilience

[Back to Security](../README.md) | [Adjacent local example: rate_limiting_and_ddos.py](rate_limiting_and_ddos.py)

## Explanation

Rate limiting bounds how frequently a client or identity may consume a resource over time. It can reduce brute-force attempts, accidental overload, and unfair usage, but application-level limits alone do not stop a distributed denial-of-service attack. Resilience also depends on capacity, upstream filtering, caching, and graceful degradation.

## Threat model

A client or large set of clients may consume CPU, memory, database connections, paid API quota, or scarce account actions. Rate limits must balance protection with legitimate bursts and shared network addresses.

## Defensive approach

Select keys and limits based on the operation, combine identity and network signals carefully, and use a shared store for enforcement across replicas. Bound request size, concurrency, queue depth, and expensive downstream work as well as request counts. The example is a deterministic in-memory sliding window for a single local process.

## Trade-offs

Strict limits can block legitimate users behind NAT or during normal bursts. Distributed counters improve consistency but add latency and failure-mode decisions. DDoS protection often requires network or hosting-provider controls beyond application code.

## Failure modes

A process-local counter resets on restart and is inconsistent across replicas. Trusting spoofable forwarding headers can make identity keys ineffective, while a costly endpoint may be abused below its request-count threshold. Returning errors without backpressure or capacity planning does not provide resilience.

## Safe practice steps

1. Run the synthetic time sequence in the example; it generates no traffic.
2. Tune policies using owned staging telemetry and a documented low-impact test plan, not unapproved load generation.
3. Define behavior when the limiter store is unavailable and coordinate application, edge, and infrastructure protections.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
