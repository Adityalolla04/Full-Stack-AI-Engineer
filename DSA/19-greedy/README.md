# Greedy Algorithms

[Back to the DSA track](../README.md) · [Run the greedy example](greedy.py)

## Concept

A greedy algorithm makes a locally attractive choice and commits to it, rather than revisiting the choice later. Its speed comes from avoiding a broad search, but that speed is useful only when the choices can be proven to preserve an optimal solution.

For selecting the maximum number of non-overlapping intervals, choosing the compatible interval that finishes earliest leaves as much room as possible for the remaining schedule. An exchange argument shows that an optimal solution can be changed to start with that earliest-finishing interval without reducing its number of selections.

## When to use it

Consider greedy methods for interval scheduling, some spanning-tree problems, and optimization problems with a provable local-choice property. Do not infer correctness just because each choice looks reasonable. If different choices lead to interacting future outcomes, dynamic programming or a full search may be necessary.

## Complexity

Many greedy algorithms run in O(n log n) time because they sort input and then scan it once. Some already ordered problems take O(n). Extra space ranges from O(1) beyond sorting to O(n) for a copied or sorted representation. Always include preprocessing and output costs.

## Decisions and pitfalls

Find the proof obligation before coding: an exchange argument, a cut property, or another invariant that guarantees a locally chosen step belongs in some optimal solution. Construct small counterexamples when the rule is uncertain. Greedy coin selection, for example, is not optimal for every denomination system. Clarify whether intervals that touch at an endpoint are compatible and apply the same convention consistently.

## Practice steps

1. Select the largest set of non-overlapping meetings by sorting on finish time.
2. Verify your compatibility rule for meetings that finish exactly when another begins.
3. Compare greedy coin selection with an optimal answer for the denominations one, three, and four; explain why the local choice fails.

## Further reading

[AlgoMaster greedy introduction](https://algomaster.io/learn/dsa/greedy-introduction) discusses choice rules and correctness reasoning.
