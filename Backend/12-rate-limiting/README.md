# Rate Limiting

[Back to Backend](../README.md)

## What it is

Rate limiting controls how frequently a client can perform an operation during an interval. It protects shared capacity, reduces accidental overload, and can make abuse more expensive. A limit may apply per account, API key, IP address, endpoint, or combination, reflecting product expectations and the cost of the work.

## How it works

A limiter tracks usage over time and allows or rejects requests under a policy. Fixed windows are simple but can allow boundary bursts; sliding windows smooth accounting; token buckets allow a configured short burst while limiting long-term average. Distributed deployments need coordinated counters so multiple instances do not each grant the full quota.

## Why and when to use it

Limits can preserve service during bursts and provide a fairness boundary. They can also reject legitimate users behind shared networks, add latency, and create hot keys or a new dependency. Routes may need different budgets. Limits complement authentication, authorization, input bounds, and capacity planning; they do not replace them.

## Common failure modes

Overly broad keys let one client consume everyone?s quota, while overly narrow keys can be evaded by creating identities. In-process counters reset on restart and disagree across replicas. Clock errors and counter-store outages need explicit policy. A generic server error encourages aggressive retries and can worsen overload.

## Study Session API scenario

The Study Session API might cap expensive calendar exports per learner while allowing normal reads more generously. The response gives retry guidance, and the key is tied to an authenticated learner rather than only a shared office IP. During a limiter-store outage, the team chooses fail-open or fail-closed based on risk. The neighboring script simulates a token bucket with a deterministic clock.

## Practice steps

1. Identify expensive routes and propose separate limits for reads and exports.
2. Choose a key and account for shared IPs, anonymous clients, and replicas.
3. Compare fixed-window and token-bucket behavior for a burst.
4. Run the deterministic example and inspect the effect of refill.

## Offline teaching example

Read this guide, then run the neighboring [rate_limiting.py](rate_limiting.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
