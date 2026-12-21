# Topological Sort

[Back to the DSA track](../README.md) · [Run the topological sort example](topological_sort.py)

## Concept

A topological ordering places every vertex of a directed graph before all vertices that depend on it. It represents a valid sequence of tasks when directed edges express prerequisite relationships. Such an ordering exists if and only if the graph is acyclic.

Kahn's algorithm repeatedly removes a vertex with indegree zero and reduces the indegrees of its outgoing neighbors. A queue of ready vertices makes the process easy to trace. A depth-first alternative appends nodes after exploring descendants and reverses the finishing order, while tracking active nodes to detect a cycle.

## When to use it

Use topological sorting for course prerequisites, build steps, dependency resolution, and other directed acyclic graph scheduling problems. It is not a general ordering for arbitrary graphs: a directed cycle means no complete prerequisite-respecting order exists. If several vertices are ready at once, more than one valid ordering may be possible.

## Complexity

An adjacency-list implementation of Kahn's algorithm takes O(V + E) time and O(V + E) space for the graph, indegrees, and ready queue. The ordering itself contains O(V) vertices. Sorting ready vertices to enforce a lexicographically smallest order adds extra cost and is not required for an arbitrary valid result.

## Decisions and pitfalls

Confirm edge direction: an edge should point from prerequisite to dependent task if that is how indegrees are computed. Include vertices with no edges, or they may silently disappear from the result. If the produced order contains fewer than all vertices, report a cycle instead of presenting it as complete. Define a tie-breaking policy only when the problem requires deterministic or smallest ordering.

## Practice steps

1. Order a set of courses from prerequisite pairs and verify every prerequisite appears first.
2. Detect a cycle by comparing the result length with the number of distinct vertices.
3. Include an isolated course, multiple simultaneously ready courses, and a dependency cycle in your tests.

## Further reading

[AlgoMaster topological sort introduction](https://algomaster.io/learn/dsa/topological-sort-introduction) reviews the dependency-ordering pattern.
