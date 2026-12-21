# Scalability

[Back to HLD](../README.md) · [Runnable example](scalability.py)

## Concept

Scalability is the ability to grow capacity as demand increases without violating the system's latency, correctness, or availability targets. It starts with finding the constrained resource, not with adding machines. CPU-bound request handling, database connections, disk throughput, network bandwidth, and a hot partition each need different remedies.

## When it helps

Use scalability analysis when a workload is growing, has predictable peaks, or must serve a large difference between typical and peak demand. Vertical scaling gives a single node more resources and is often operationally simple up to a limit. Horizontal scaling adds nodes and can raise total capacity, but only when requests and state can be divided or coordinated efficiently.

## Design decisions and trade-offs

First estimate demand and identify the bottleneck using measurements or explicit assumptions. Stateless application replicas are usually straightforward to add behind a load balancer; stateful components require decisions about partitioning, replication, coordination, and rebalancing. Autoscaling can control cost under variable demand, but reaction time, warm-up, and downstream capacity matter. Scaling one tier alone may simply move the queue to another tier.

## Failure modes

A scaled-out service can still fail through a shared database, exhausted connection pools, uneven hot keys, or a synchronized traffic spike. Replicas also do not automatically improve availability if they share a failure domain. Scaling without load tests can hide saturation until bursts arrive, while aggressive autoscaling may amplify an overloaded dependency.

## Example: study-session summaries

A study app grows from a few hundred active learners to tens of thousands. Adding API replicas addresses CPU saturation from session requests, but summary generation also overloads one relational database. Moving summary computation to workers and caching popular read results addresses separate bottlenecks; database partitioning is considered only after query and capacity evidence justify its added complexity.

## Practice prompts

Estimate request volume and stored session data for 1,000 and 100,000 users, stating your assumptions. Which resource saturates first under a tenfold peak, and what measurement would distinguish an application bottleneck from a database bottleneck?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/scalability). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
