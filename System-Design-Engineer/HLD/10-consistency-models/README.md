# Consistency Models

[Back to HLD](../README.md) · [Runnable example](consistency_models.py)

## Concept

A consistency model specifies what values a reader may observe relative to completed writes and to other readers. Linearizability presents operations as if they occurred atomically in one real-time order. Eventual consistency allows replicas to disagree temporarily but expects convergence if updates stop. Causal consistency preserves cause-and-effect order, while session guarantees such as read-your-writes constrain what one client sees.

## When it helps

State the model when different parts of a product can tolerate different freshness. Financial transfers, permissions, and unique reservations often need stronger coordination than analytics, likes, or feed counters. Session guarantees can offer a useful user experience without making every read globally linearizable.

## Design decisions and trade-offs

For each operation, define the invariant and the observable guarantee, then select an implementation that can provide it: leader reads, quorum coordination, version tokens, or asynchronous replication. Stronger ordering can increase latency and reduce availability under network trouble. Eventual consistency requires a convergence rule, and causal or session guarantees require enough metadata or routing state to preserve the promised history.

## Failure modes

“Strong” is ambiguous unless it names an observable property. An eventually consistent permission update can leave revoked access visible on a stale replica, which may be unacceptable. A read routed to a lagging replica can violate read-your-writes, and concurrent updates can silently overwrite each other without a merge or conflict policy.

## Example: document editing

After a learner edits a note, the editing session reads from the leader or carries a version token so the learner sees that edit immediately. Other readers may see it after replication catches up. Permission revocation uses a stronger path or a short-lived authorization cache because serving stale access could expose a private document.

## Practice prompts

Define the consistency guarantee for a user's profile edit, an analytics counter, and a document permission change. For each, describe a specific sequence of writes and reads that should or should not be observable.

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/consistency-models). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
