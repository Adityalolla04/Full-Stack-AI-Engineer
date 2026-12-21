# Data Structures and Algorithms

This track contains 21 focused guides and one runnable, self-contained Python example beside each guide. The examples use only Python's standard library and small local inputs, and they print their results without asking for input or changing files. Read the explanation first, predict the example's output, then run it and explain why the algorithm works.

## A practical study loop

1. Read a topic guide and restate its central idea from memory.
2. Before running the linked example, predict its result and identify the important invariant or decision rule.
3. Run the example, trace the data by hand, and change a small input to test an edge case.
4. Complete the guide's practice steps in your own scratch space. Compare a straightforward solution with the data structure or technique that improves it.
5. Revisit the topic after a day, a week, and a month. Mark it learned only when you can explain the trade-offs and implement the approach without copying.

## Choosing an approach

Start from the shape of the problem rather than the name of an algorithm. Repeated membership, counting, or key-to-value lookups often suggest hashing. Sorted data may permit binary search or two pointers. Contiguous ranges suggest a sliding window when state can be updated as its boundaries move, or prefix sums when many range queries need quick answers. A next-greater or nested-structure question may call for a stack; repeated selection of the next smallest or largest item may call for a heap.

For relationships, first identify whether the graph is unweighted, weighted, directed, cyclic, or disconnected. Breadth-first search finds fewest-edge paths in unweighted graphs; topological ordering is only possible for directed acyclic graphs; Dijkstra requires non-negative edge weights. Union-find is useful for incremental component merges, not arbitrary edge removal. For optimization, look for a proof before trusting a greedy choice; use dynamic programming when the problem has reusable overlapping subproblems and a well-defined state.

For every candidate, state the input constraints, required output, invariant, time cost, and extra-space cost. Account for sorting, copying, recursion depth, and output size. Prefer the simplest correct approach that meets the constraints, and test empty, singleton, duplicate, unreachable, and boundary inputs where they apply.

## Concept index

1. [Arrays and Strings guide](01-arrays-and-strings/README.md) · [example](01-arrays-and-strings/arrays_and_strings.py)
2. [Hashing guide](02-hashing/README.md) · [example](02-hashing/hashing.py)
3. [Two Pointers guide](03-two-pointers/README.md) · [example](03-two-pointers/two_pointers.py)
4. [Sliding Window guide](04-sliding-window/README.md) · [example](04-sliding-window/sliding_window.py)
5. [Prefix Sum guide](05-prefix-sum/README.md) · [example](05-prefix-sum/prefix_sum.py)
6. [Binary Search guide](06-binary-search/README.md) · [example](06-binary-search/binary_search.py)
7. [Stack and Queue guide](07-stack-and-queue/README.md) · [example](07-stack-and-queue/stack_and_queue.py)
8. [Monotonic Stack guide](08-monotonic-stack/README.md) · [example](08-monotonic-stack/monotonic_stack.py)
9. [Linked List guide](09-linked-list/README.md) · [example](09-linked-list/linked_list.py)
10. [Recursion guide](10-recursion/README.md) · [example](10-recursion/recursion.py)
11. [Backtracking guide](11-backtracking/README.md) · [example](11-backtracking/backtracking.py)
12. [Trees and BST guide](12-trees-and-bst/README.md) · [example](12-trees-and-bst/trees_and_bst.py)
13. [Heap and Priority Queue guide](13-heap-and-priority-queue/README.md) · [example](13-heap-and-priority-queue/heap_and_priority_queue.py)
14. [Tries guide](14-tries/README.md) · [example](14-tries/tries.py)
15. [Graphs, BFS, and DFS guide](15-graphs-bfs-and-dfs/README.md) · [example](15-graphs-bfs-and-dfs/graphs_bfs_and_dfs.py)
16. [Topological Sort guide](16-topological-sort/README.md) · [example](16-topological-sort/topological_sort.py)
17. [Dijkstra guide](17-dijkstra/README.md) · [example](17-dijkstra/dijkstra.py)
18. [Union Find guide](18-union-find/README.md) · [example](18-union-find/union_find.py)
19. [Greedy guide](19-greedy/README.md) · [example](19-greedy/greedy.py)
20. [Dynamic Programming guide](20-dynamic-programming/README.md) · [example](20-dynamic-programming/dynamic_programming.py)
21. [Complexity and Sorting Foundations guide](21-complexity-and-sorting-foundations/README.md) · [example](21-complexity-and-sorting-foundations/complexity_and_sorting_foundations.py)
