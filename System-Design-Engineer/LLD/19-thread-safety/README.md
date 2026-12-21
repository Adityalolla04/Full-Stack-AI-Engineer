# Thread Safety

[Back to LLD](../README.md) · [Runnable example](thread_safety.py)

## Concept

Thread safety means an object or operation preserves its invariants when multiple threads access shared state concurrently. Operations that look simple may consist of several steps that interleave with another thread. Correctness requires synchronizing the full invariant or assigning ownership so concurrent actors cannot mutate it unsafely.

## When it helps

Reason about thread safety when requests, background workers, callbacks, or timers can share mutable objects. In-process locks protect only actors that share that lock; database transactions or compare-and-swap may be needed for shared state across processes. The Python GIL does not make a multi-step check-then-update atomic or protect state accessed by other processes.

## Design decisions and trade-offs

Prefer immutable data or single-owner message passing when practical. Otherwise identify the smallest critical section that preserves the invariant, select a lock or atomic primitive, and define lock ordering. Avoid holding a lock across slow I/O. Database row locks and conditional updates can preserve capacity constraints across application replicas, though they introduce contention and transaction costs.

## Failure modes

Locking a read and write separately still permits a race between check and update. Inconsistent lock ordering can deadlock; broad locks reduce throughput; and unsynchronized mutable objects can expose partial updates. Fixing an in-process race with a thread lock does not solve a cross-process race.

## Example: limited seat booking

Two booking workers read that one seat remains, then both decrement the count and confirm a booking. A database transaction can conditionally reserve the seat only if capacity is still positive, ensuring one winner across all workers. The application reports the losing request as sold out rather than relying on a process-local mutex.

## Practice prompts

Write an interleaving timeline in which two workers overbook the last seat. Compare a process-local lock, a database conditional update, and single-owner queue processing; which remains correct when requests run on separate hosts?

## Reference

[Reading reference; supplementary original study notes](https://algomaster.io/practice/concurrency). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
