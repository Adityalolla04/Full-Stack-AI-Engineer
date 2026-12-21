# Dijkstra's Algorithm

[Back to the DSA track](../README.md) · [Run the Dijkstra example](dijkstra.py)

## Concept

Dijkstra's algorithm finds shortest distances from one source in a graph with non-negative edge weights. It keeps the best known distance for each vertex and repeatedly settles the vertex with the smallest tentative distance. When a shorter route to a neighbor is found, the neighbor's estimate is improved.

A min-heap selects the next candidate efficiently. Since Python's heap does not update an existing entry in place, an improved distance is pushed as a new entry; an older entry is ignored when it is later removed. This stale-entry check is essential to avoid reprocessing outdated information.

## When to use it

Choose Dijkstra for non-negative weighted shortest-path problems from one source. For an unweighted graph, BFS is simpler and faster. Negative edge weights invalidate Dijkstra's greedy settlement rule; use an algorithm designed to handle them. For all-pairs shortest paths, compare repeated single-source runs with an algorithm suited to the graph size and density.

## Complexity

With an adjacency list and a binary heap, the common bound is O((V + E) log V), often written O(E log V) for connected graphs, with O(V + E) space for the graph, distance map, and heap entries. An unreachable vertex keeps an infinite distance. A parent map adds O(V) space if a path must be reconstructed.

## Decisions and pitfalls

Verify every weight is non-negative before relying on the result. Add a neighbor to the heap only after its distance improves, and skip stale heap entries. Distances are not the same as paths, so retain predecessor information if the actual route is required. Distinguish an unreachable vertex from a source with distance zero, and include zero-weight edges in tests.

## Practice steps

1. Compute shortest distances and predecessor links in a small weighted graph.
2. Reconstruct the path to one destination and report no route when the destination is unreachable.
3. Test a direct expensive edge against a cheaper multi-edge route, a zero-weight edge, and an isolated vertex.

## Further reading

[AlgoMaster Dijkstra overview](https://algomaster.io/learn/dsa/dijkstras-algorithm) presents the shortest-path method and its priority queue.
