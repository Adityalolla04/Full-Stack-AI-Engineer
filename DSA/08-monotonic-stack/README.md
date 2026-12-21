# Monotonic Stack

[Back to the DSA track](../README.md) · [Run the monotonic stack example](monotonic_stack.py)

## Concept

A monotonic stack keeps its stored candidates in increasing or decreasing order. When a new value arrives, it can resolve earlier candidates that are no longer waiting for a suitable greater or smaller value. The stack stores only unresolved positions, so work that seemed to require comparing every pair can often be completed in one pass.

For next-greater values, each index is pushed until a later, larger value arrives; that value answers the pending query for one or more earlier indices. Storing indices rather than values makes it possible to write each answer in its original position and compare against the input.

## When to use it

Consider this pattern for next-greater or next-smaller questions, nearest larger or smaller neighbors, and spans where candidates become permanently irrelevant as the scan advances. A normal stack is sufficient when there is no ordering relation to preserve. A heap may fit better when the next candidate is selected by a global priority rather than by the current sequence position.

## Complexity

Although a nested loop may be the first idea, each position is pushed once and popped at most once. The total running time is therefore O(n), with O(n) worst-case auxiliary space for the stack and result. This amortized analysis is important: one incoming value can pop many items, but those items cannot be popped again.

## Decisions and pitfalls

Choose whether the monotonic order is increasing or decreasing based on the exact question, and decide whether equality resolves a candidate. Strictly greater and greater-than-or-equal are different problems. Preserve indices when duplicates or output positions matter. Unresolved stack entries at the end should keep the problem's defined default result rather than being treated as an error.

## Practice steps

1. Find the next greater value to the right for every element, leaving a clear sentinel for elements that have none.
2. Solve the daily-temperatures problem by storing positions and reporting distances rather than values.
3. Test increasing, decreasing, and repeated inputs to verify how your comparison handles equality.

## Further reading

[AlgoMaster monotonic stack introduction](https://algomaster.io/learn/dsa/monotonic-stack-introduction) gives more examples of resolving candidates.
