# Singleton

[Back to LLD](../README.md) · [Runnable example](singleton.py)

## Concept

A singleton restricts construction so one managed instance is reused within a defined scope, usually one process or application container. It combines an instance-lifetime decision with a global access mechanism. That scope is not automatically one instance across multiple worker processes, containers, or machines.

## When it helps

Use a singleton sparingly when a resource truly must be unique within a runtime and its lifecycle is stable, such as a process-wide registry or immutable configuration snapshot. Dependency injection can provide the same shared lifetime while keeping dependencies visible. A service that merely needs one instance in the current setup may not need a global construction restriction.

## Design decisions and trade-offs

Specify who owns initialization, whether construction can race across threads, how failure during initialization is handled, and whether the instance can be reset. Global access simplifies lookup but hides dependencies and complicates parallel tests. If the object contains mutable state, define synchronization and lifecycle boundaries; if configuration changes, define refresh semantics.

## Failure modes

Unsynchronized lazy initialization can create multiple instances under concurrency. Hidden global state leaks between tests and makes tests order-dependent. A process-local singleton can be mistaken for cluster-wide coordination, and a singleton that holds a failed or stale connection may remain unusable for the process lifetime.

## Example: application settings

An application loads immutable settings at startup and injects the same settings object into its services through the dependency container. This provides one instance per application without each class reaching into a global singleton. If settings must reload, a dedicated provider can replace the snapshot atomically and define what in-flight requests observe.

## Practice prompts

Compare a process-wide singleton and explicit shared-object injection for application settings. How would tests isolate two configurations, and what would change if the application runs in four separate worker processes?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/singleton). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
