# Union Find

[Back to the DSA track](../README.md) · [Run the union find example](union_find.py)

## Concept

Union-find, also called disjoint-set union, maintains a collection of non-overlapping groups. Find returns a representative for the group containing an item; union merges the groups of two items. It is efficient when relationships are added over time and the main question is whether two items are now connected.

Path compression shortens paths during find, while union by size or rank attaches the smaller tree beneath the larger one. Together these techniques keep the structure very shallow over a sequence of operations.

## When to use it

Use union-find for incremental connectivity, counting components, cycle detection in undirected graphs, and Kruskal's minimum spanning tree algorithm. It is not suited to arbitrary deletions, because removing an edge may split a component and cannot generally be undone from the representative alone. For dynamic connectivity with deletions, a more specialized approach is needed.

## Complexity

With path compression and union by size or rank, a sequence of m operations over n elements takes amortized O(m α(n)) time, where α is the inverse Ackermann function and grows so slowly that it is effectively constant for practical input sizes. Storage is O(n). Without the optimizations, a chain-shaped structure can make find O(n).

## Decisions and pitfalls

Count a merge only when two distinct representatives are joined. Keep the representative lookup separate from the union operation, and update the component count only after a successful merge. Decide how elements are indexed or mapped to identifiers. Do not mistake the parent forest for the original graph; it stores connectivity summaries, not every edge.

## Practice steps

1. Process edge additions and report the number of connected components after each merge.
2. Detect the first redundant edge in an undirected graph.
3. Test a self-connection, duplicate connection, already-connected pair, and an initially isolated element.

## Further reading

[AlgoMaster union-find introduction](https://algomaster.io/learn/dsa/union-find-introduction) discusses connectivity and the two optimizations.
