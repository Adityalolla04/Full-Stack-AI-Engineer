# Graphs, Breadth-First Search, and Depth-First Search

[Back to the DSA track](../README.md) · [Run the graphs, BFS, and DFS example](graphs_bfs_and_dfs.py)

## Concept

A graph models entities as vertices and relationships as edges. An adjacency list stores each vertex's neighbors and is usually a natural representation for a sparse graph. An adjacency matrix gives constant-time edge lookup but requires space proportional to the square of the number of vertices.

Breadth-first search explores a graph in layers using a queue. Depth-first search follows a branch until it cannot continue, then backtracks, using recursion or an explicit stack. Both require a visited set in cyclic graphs. A traversal started at one vertex does not automatically cover disconnected components.

## When to use it

Use BFS for reachability, connected components, and shortest paths measured by number of edges in an unweighted graph. Use DFS for exploring structure, detecting cycles, building traversal orders, and following paths deeply. For shortest weighted paths, use an appropriate weighted-graph algorithm rather than assuming BFS is sufficient.

## Complexity

With an adjacency list, a complete BFS or DFS visits each vertex and examines each edge, taking O(V + E) time and O(V) additional space for visited state, the frontier, and output. An adjacency matrix uses O(V squared) space and may require O(V squared) time to find all neighbors. Treat an undirected edge as appearing in both endpoint lists when counting adjacency entries.

## Decisions and pitfalls

Decide whether edges are directed, whether the graph is weighted, and whether every vertex must be visited. Mark nodes when they are enqueued or pushed so cycles do not create duplicate work. A BFS distance is a fewest-edge count only when all edges have equal cost. Include isolated vertices and disconnected components when the problem asks about the whole graph.

## Practice steps

1. Count connected components in an undirected graph, including isolated vertices.
2. Find the shortest unweighted path and reconstruct its vertices from a predecessor map.
3. Implement both traversals for a graph with a cycle and a disconnected component; explain what state each frontier stores.

## Further reading

[AlgoMaster BFS introduction](https://algomaster.io/learn/dsa/bfs-introduction) provides additional graph traversal examples.
