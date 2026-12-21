# Arrays and Strings

[Back to the DSA track](../README.md) · [Run the arrays and strings example](arrays_and_strings.py)

## Concept

An array-like sequence stores elements in a defined order, so an element can be addressed by its position. Python lists are dynamic arrays: indexing is direct, while inserting or removing near the beginning can require shifting later elements. A string is an ordered sequence of characters, but Python strings are immutable. Operations that appear to alter a string create a new string instead.

Iteration, slicing, and searching are common ways to transform or inspect sequences. Slices are convenient, but they make a new sequence rather than a live view. Repeatedly building a long string by adding one small piece at a time may copy accumulated text repeatedly; collect pieces and join them when that is clearer and more efficient.

## When to use it

Use sequence operations when order, positions, neighboring elements, or a full traversal matter. A list is a natural fit for indexed collections that change size. A string is appropriate for text that is read or transformed into new text. If the task is primarily fast membership or frequency counting, consider a set or dictionary instead of repeatedly scanning a list.

## Complexity

List indexing and replacing an existing element take O(1). Traversal, searching without a useful index, copying, and slicing k elements take O(n) or O(k), respectively. Inserting or deleting near the front or middle is O(n) because elements shift. Concatenating immutable strings can cost proportional to the resulting length each time. Space for a copied slice or transformed result is proportional to its size.

## Decisions and pitfalls

Confirm whether the task needs the original order, whether mutation is allowed, and whether a copy is acceptable. Choose a loop when it makes bounds and mutation clear; choose a built-in sequence operation when it expresses the same work more simply. Check empty sequences, one-element inputs, negative indices, and slice endpoints. Do not confuse a copied slice with a view, assume insertion is constant time, or mutate a collection while traversing it without a deliberate plan.

## Practice steps

1. Reverse the order of words in a sentence while preserving each word's spelling; decide how repeated spaces should be handled.
2. Rotate a list by a distance that can exceed its length. Test zero distance, an empty list, and a distance larger than the list.
3. Compare a direct repeated scan with a one-pass approach and explain which input sizes would justify the extra bookkeeping.

## Existing study material

The [existing-work guide](EXISTING-WORK.md) documents imported material and its coverage.

## Further reading

[AlgoMaster arrays introduction](https://algomaster.io/learn/dsa/arrays-introduction) is an optional reference for additional examples.
