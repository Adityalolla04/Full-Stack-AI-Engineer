# CAP Theorem

[Back to HLD](../README.md) · [Runnable example](cap_theorem.py)

## Concept

CAP describes a constraint that matters when a distributed data system is partitioned by a communication failure. During a partition, it cannot guarantee both linearizable consistency, where operations appear to occur in one real-time order, and availability for every request to a non-failed node. Outside a partition, the theorem does not say a system must permanently sacrifice one of those properties.

## When it helps

Use CAP reasoning to make partition behavior explicit for operations that span replicas. Consistency in CAP is not a synonym for all consistency models, and availability here is not a service-level uptime percentage. The practical question is which requests can safely complete on each side of a partition and whether the business can tolerate rejection, stale reads, or temporary divergence.

## Design decisions and trade-offs

For each operation, choose whether a node without quorum rejects or delays it, or accepts it with weaker coordination and reconciles later. The answer can differ by operation: a balance transfer may require an agreed order, while a view counter may accept temporary divergence. Quorums, leases, and consensus change the conditions for serving requests, but do not make a network partition disappear.

## Failure modes

“Choose any two” obscures the partition condition and the precise guarantees being traded. Treating every database as purely CP or AP ignores configuration and operation type. Accepting writes on both sides without a conflict policy can produce irreconcilable state; rejecting every request can unnecessarily deny safe reads.

## Example: course enrollment

During a cross-region network partition, two enrollment regions cannot both promise a single immediate global ordering for the last available seat and independently approve a request. The service routes that reservation through a quorum and may reject or defer enrollment on the isolated side. A course-view counter can still accept local increments and merge them later because temporary divergence is acceptable.

## Practice prompts

For the last seat in a course, specify what each region returns during a partition and why. Repeat the analysis for a view counter, naming the exact consistency and availability guarantees rather than labeling the whole service.

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/cap-theorem). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
