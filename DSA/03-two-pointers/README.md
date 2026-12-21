# Two Pointers

[Back to the DSA track](../README.md) · [Run the two pointers example](two_pointers.py)

## Concept

Two pointers are positions in a sequence that move according to a rule. Opposite-end pointers can narrow a search in sorted data; same-direction pointers can separate items being read from the portion already written. The technique replaces many nested comparisons with a controlled scan.

The key is not merely using two indices. Correctness comes from showing that each move safely eliminates candidates or maintains the processed portion of the sequence. For a sorted pair-sum problem, comparing the smallest and largest remaining values tells which endpoint can no longer be part of a solution.

## When to use it

Look for this pattern when input is sorted, the task compares pairs or subarrays at opposite ends, or an in-place transformation can use a read position and a write position. It is often useful for removing duplicates from sorted data, merging sorted sequences, or checking a palindrome. If data is unsorted and sorting would discard important original order, a hash table may be a better fit.

## Complexity

A typical two-pointer pass examines each element a constant number of times, taking O(n) time. It can use O(1) extra space when it updates a sequence in place or keeps only indices. Sorting first costs O(n log n) time and may require additional space, so include that cost when the input is not already ordered.

## Decisions and pitfalls

Write down what each pointer represents, which invariant must hold, and what proof justifies moving either pointer. Check whether duplicates are allowed and whether the result should contain values or original indices. Be careful with crossing conditions and endpoint inclusion. An unjustified pointer move can skip the only valid answer; two pointers do not make an arbitrary unsorted search safe.

## Practice steps

1. Find a pair with a target sum in a sorted sequence and return its positions.
2. Remove duplicates from a sorted sequence in place while preserving the original order of distinct values.
3. Trace every movement on a case with no answer, repeated values, and a sequence of length zero or one.

## Further reading

[AlgoMaster two pointers introduction](https://algomaster.io/learn/dsa/two-pointers-introduction) provides additional pattern examples.
