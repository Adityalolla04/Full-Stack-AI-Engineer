# Dynamic Programming

[Back to the DSA track](../README.md) · [Run the dynamic programming example](dynamic_programming.py)

## Concept

Dynamic programming stores solutions to subproblems so they do not have to be recomputed. It is useful when subproblems overlap and an optimal solution can be expressed using smaller states. A complete formulation names the state, the transition, the base cases, the evaluation order, and how the requested result is extracted.

Memoization evaluates a recurrence on demand and caches results, often keeping a recursive view of the problem. Bottom-up tabulation fills states in an order that ensures every dependency is already known. The two methods express related reasoning but differ in call-stack use and which states they compute.

## When to use it

Use dynamic programming for problems such as minimum-cost choices, counting ways, sequence alignment, and optimization over prefixes or capacities. Look for repeated subproblems and a manageable state space. If the choices admit a proof that a single greedy decision is safe, that may be more efficient; if every partial state is unique, caching may add overhead without avoiding work.

## Complexity

The usual time and space costs are the number of distinct states multiplied by the work to compute each state. For minimum coins up to amount A with C denominations, a one-dimensional table takes O(AC) time and O(A) space. Memoized recursion also consumes call-stack space proportional to its maximum depth. A poorly chosen state can make a correct recurrence impractical.

## Decisions and pitfalls

Write in words what each state means before filling a table. Ensure every transition moves toward a base case or an already-computed state. Distinguish impossible states from valid zero-cost answers; initialize unreachable states with a sentinel rather than zero. Check that the table dimensions cover all boundary states, and avoid storing redundant information.

## Practice steps

1. Find the minimum number of coins for a target amount and report when no combination is possible.
2. Solve the climbing-stairs count with both memoization and bottom-up state definitions.
3. Define a two-dimensional state for longest common subsequence, then test empty inputs and identical sequences.

## Further reading

[AlgoMaster dynamic programming introduction](https://algomaster.io/learn/dsa/dp-introduction) covers state design and common recurrences.
