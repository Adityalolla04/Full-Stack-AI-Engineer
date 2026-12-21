# Blue-Green Deploys

[Back to DevOps](../README.md) · [Offline Python example](blue_green_deploys.py)

## In plain language

Blue-green deployment keeps two release environments available: one serves current traffic while the other is prepared with a candidate release. Once the candidate passes checks, traffic is switched to it. The previous environment can remain available as a rollback target until the new release is trusted.

## How it works and where it helps

The team deploys a release to the inactive environment, verifies readiness and compatibility, then changes a routing decision. The switch may happen through a load balancer, service selector, or other traffic control. If user-impacting failures appear, routing can move back to the prior environment while the issue is investigated.

This approach can make application rollback fast and reduce deployment downtime. It is especially useful when releases are compatible with the same data and the team can provision the extra capacity. It does not automatically roll back database changes or every external side effect.

## Trade-offs and failure modes

Keeping two environments costs additional capacity. A candidate may pass shallow health checks but fail under real traffic. Incompatible schema changes can make switching back unsafe, and stateful sessions may be lost or routed inconsistently. Traffic changes can propagate gradually, so the old environment should not be removed immediately. Rollback must be tested before an incident.

## Practice

1. Explain which environment serves traffic before and after the simulated switch.
2. Add a candidate health failure to the simulation and describe the safe response.
3. Identify one database migration that would make rollback risky and how an expand-and-contract sequence helps.
4. Decide what signal and observation period should be required before retiring the previous environment.

## Offline example

The [Python simulation](blue_green_deploys.py) switches an in-memory traffic pointer between two labels and demonstrates rollback. It runs no application, changes no routing, and contacts no service.
