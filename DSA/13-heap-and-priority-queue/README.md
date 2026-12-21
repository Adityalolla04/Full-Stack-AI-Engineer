# Heap and Priority Queue

[Back to the DSA track](../README.md) · [Run the heap and priority queue example](heap_and_priority_queue.py)

## Concept

A priority queue removes the item with the most urgent priority, rather than the item that arrived first. A binary heap supports this by maintaining a partial order: its root is the smallest or largest item, but the entire backing array is not sorted. Python's standard-library heap operations provide a min-heap.

Heaps are valuable when priorities change as new candidates arrive or when only a small number of the best items are needed. A tuple can carry a priority, a sequence number, and a payload; the sequence number provides deterministic ordering among equal priorities without comparing payload objects.

## When to use it

Use a heap for schedulers, repeated minimum or maximum extraction, best-first search, and streaming top-k problems. If every item must be output in sorted order and all are already present, sorting once may be simpler. A queue is preferable when arrival order alone determines service.

## Complexity

Inspecting the root takes O(1). Inserting an item or removing the root takes O(log n), and building a heap from n items can take O(n). A heap of k retained candidates uses O(k) space; sorting all items uses O(n) additional output or working space depending on the chosen method. Repeatedly extracting all n values takes O(n log n).

## Decisions and pitfalls

Decide whether smaller or larger priorities should be served first, and define a tie-break rule. Do not expect arbitrary membership checks to be efficient in a heap; they require a scan unless extra indexing is maintained. When priorities can change, a heap entry may become stale and need to be skipped or updated through a supported structure. Remember that heap order applies only between parents and children, not to all pairs in the array.

## Practice steps

1. Keep only the k most frequent values from a collection and choose how equal frequencies are ordered.
2. Merge several already sorted streams by repeatedly selecting the next smallest item.
3. Simulate a scheduler with tied priorities and explain why your tie-break field makes its output repeatable.

## Further reading

[AlgoMaster heaps introduction](https://algomaster.io/learn/dsa/heaps-introduction) provides additional priority-queue examples.
