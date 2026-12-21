# Consistent Hashing

[Back to HLD](../README.md) · [Runnable example](consistent_hashing.py)

## Concept

Consistent hashing maps both data keys and nodes to positions on a circular hash space. A key is assigned to the next node on the ring; when membership changes, typically only keys near the joining or departing node need reassignment. Virtual nodes give each physical machine several ring positions, smoothing distribution and allowing different node capacities to receive different weights.

## When it helps

The technique is useful when many keys must be spread across a changing pool of cache servers or storage partitions and moving all keys at every membership change is costly. It is a placement strategy, not a complete storage system. Replication, failure detection, data transfer, and consistency must still be designed separately.

## Design decisions and trade-offs

Choose the hash function, number of virtual nodes, node weights, and replication factor. More virtual nodes improve balance but increase ring metadata and placement work. A stable key and stable membership view are necessary for clients to agree on routing. Decide how a new node warms its assigned keys and whether reads can fall back to old owners during migration.

## Failure modes

Uneven ring positions can leave a node responsible for far more keys than expected, and a single hot key remains hot even with a well-balanced ring. Different clients using different membership views may route writes inconsistently. Removing a failed node can overload its neighbors, while rapid membership flapping repeatedly moves data.

## Example: distributed cache

A study-summary cache maps each learner-topic key to a ring of cache nodes. Adding a node remaps only a subset of keys instead of flushing the entire cache. Three virtual positions per physical node help distribute ownership, while a separate replication policy keeps selected entries available after one cache node fails.

## Practice prompts

Draw a ring with three nodes and track several keys before and after adding a fourth node. How do virtual nodes change distribution, and what separate policies are needed to handle a hot key or a failed owner?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/consistent-hashing). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
