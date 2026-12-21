# Hashing

[Back to the DSA track](../README.md) · [Run the hashing example](hashing.py)

## Concept

A hash table maps keys to values so an algorithm can find information by key instead of searching every item. Python's dictionary stores key-value pairs, and a set stores distinct keys. A hash value helps select where a key is stored; collisions are handled internally, and equality is still used to distinguish different keys.

Hashing is especially useful when a scan can remember just enough about earlier elements to answer a later query. In two-sum, for example, each value can be checked against the complement already seen. A frequency table can count duplicates, group records by a property, or track whether a value has appeared.

## When to use it

Choose a dictionary when the algorithm needs frequencies, original positions, or an association from one key to another. Choose a set when only membership or uniqueness matters. Prefer a sequence when order or repeated indexed access is central, and consider sorting when a deterministic ordered traversal is needed or hash storage is too costly.

## Complexity

Dictionary and set membership, insertion, and removal are O(1) on average, making a single pass often O(n). In unusual collision-heavy cases, an individual operation can degrade toward O(n). Storing n distinct entries uses O(n) extra space. The average-case bound is a useful expectation, not a guarantee of worst-case constant time.

## Decisions and pitfalls

Decide exactly what information must be retained: a set loses counts and indices, while a dictionary can preserve both. Keys must be hashable, and mutable values should not be used as keys. For duplicate-sensitive problems, decide whether the current item may match itself before adding it to the table. Preserve a deterministic result when multiple answers are possible, and test repeated values, missing matches, and keys with equal values.

## Practice steps

1. Find two indices whose values add to a target, including a case where the same value occurs twice.
2. Group words by their letter frequencies, then decide how your grouping treats letter case and punctuation.
3. For each task, explain what the table stores and why a set or a full scan would not preserve the required information.

## Existing study material

The [existing-work guide](EXISTING-WORK.md) documents imported material and its coverage.

## Further reading

[AlgoMaster hash tables introduction](https://algomaster.io/learn/dsa/hash-tables-introduction) offers another explanation of hash-table fundamentals.
