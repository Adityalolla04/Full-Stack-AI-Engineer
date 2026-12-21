# Binary Search

[Back to the DSA track](../README.md) · [Run the binary search example](binary_search.py)

## Concept

Binary search repeatedly halves a search space using an ordering or monotonic condition. On a sorted sequence, each comparison tells which half can be discarded. The same pattern can find a boundary, such as the first value that meets a condition, or search for the smallest feasible answer when feasibility changes monotonically.

Boundary searches are often more useful than checking for any one matching element. A lower-bound search finds the first position whose value is at least a target; an upper-bound search finds the first position strictly greater. Together they identify the full range of duplicates.

## When to use it

Use binary search when the data is sorted or when a yes/no predicate partitions candidates into a false prefix and a true suffix (or the reverse). It is appropriate when comparisons are cheap and a correct invariant can be maintained. If the data is not ordered and there is no monotonic predicate, a linear scan is safer; sorting first may cost more than it saves for a single query.

## Complexity

Searching a sorted sequence takes O(log n) comparisons and O(1) extra space in an iterative implementation. Sorting unsorted input first costs O(n log n), and that preprocessing should be counted. A recursive implementation uses O(log n) call-stack space.

## Decisions and pitfalls

Specify the interval convention, loop condition, and meaning of each boundary before coding. When searching for a boundary, maintain an invariant that separates known-good and known-bad positions. Duplicates require explicit first-or-last behavior. Watch empty input, absent targets, endpoints, and midpoint rounding. An incorrect update can leave the interval unchanged and cause an infinite loop.

## Practice steps

1. Find the first and last occurrence of a target in a sorted sequence with duplicates.
2. Find the insertion position for an absent value and explain why it is also a lower bound.
3. Test an empty sequence, a target below every value, a target above every value, and repeated values at an endpoint.

## Further reading

[AlgoMaster binary search introduction](https://algomaster.io/learn/dsa/binary-search-introduction) discusses boundary-search variants.
