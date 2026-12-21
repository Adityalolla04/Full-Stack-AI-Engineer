# Complexity and Sorting Foundations

[Back to the DSA track](../README.md) · [Run the complexity and sorting foundations example](complexity_and_sorting_foundations.py)

## Concept

Algorithmic complexity describes how time and additional memory grow as input size grows. Big O notation gives an asymptotic upper bound that helps compare scaling, not exact seconds. Constant work remains O(1); repeated halving is O(log n); a full scan is O(n); efficient comparison sorting is O(n log n); and comparing every pair is commonly O(n squared).

Sorting provides order that can simplify search, deduplication, and greedy decisions. Merge sort repeatedly combines sorted portions and is stable when equal items retain their input order. Other sorting methods make different trade-offs: quicksort is often fast on average but has a quadratic worst case without safeguards, while insertion sort can be effective on small or nearly ordered inputs but is quadratic in the general case. Python's built-in sort is usually the practical default.

## When to use it

Estimate complexity before choosing an algorithm, especially when constraints are large or repeated work is involved. Use sorting when ordered output is required or later steps benefit enough to justify preprocessing. Choose a stable sort when records with equal keys must keep their relative order; choose a lower-memory method when space is constrained. For general production Python, prefer the built-in sort unless the algorithm itself is the subject of study.

## Complexity

The example implements bottom-up merge sort with O(n log n) time and O(n) auxiliary space. Its iterative construction avoids recursive call-stack growth. Doubling input size roughly doubles a linear scan, multiplies quadratic work by about four, and adds a modest factor to n log n work. Include input copying, temporary storage, recursion depth, and output size in a full analysis.

## Decisions and pitfalls

State whether a bound is worst-case, average-case, or amortized and distinguish auxiliary space from space used by the output. Count comparisons and movement as well as visible loops; a nested loop is not always quadratic if its inner work shrinks geometrically, and a built-in operation may hide a copy. Measure real workloads when constant factors matter, but do not use a benchmark to replace asymptotic reasoning.

## Practice steps

1. Compare merge sort, quicksort, and insertion sort by stability, auxiliary space, and worst-case behavior.
2. Estimate how the work changes when an input grows from n items to twice as many for linear, n log n, and quadratic algorithms.
3. Sort records with equal keys and decide whether their original order must remain stable.

## Further reading

[AlgoMaster Big O introduction](https://algomaster.io/learn/dsa/big-o-introduction) introduces common growth rates and comparison techniques.
