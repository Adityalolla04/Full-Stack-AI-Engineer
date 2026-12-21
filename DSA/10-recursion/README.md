# Recursion

[Back to the DSA track](../README.md) · [Run the recursion example](recursion.py)

## Concept

Recursion solves a problem by defining it in terms of smaller instances of the same problem. Every recursive process needs a base case that stops, and each recursive step must make measurable progress toward that case. The call stack remembers the unfinished work for each active call.

The structure can mirror naturally recursive objects and choices, including trees and divide-and-conquer algorithms. It is often easier to reason about than an explicit loop when the smaller-problem relationship is clear, but the elegance of the definition does not make stack use disappear.

## When to use it

Use recursion when the problem has a clear self-similar structure, when traversing tree-shaped data, or when divide-and-conquer reduces a problem into independent smaller parts. Prefer iteration or an explicit stack for a very deep chain, when Python's recursion limit may be reached, or when the state is more naturally maintained in a loop.

## Complexity

Total time depends on how many calls are made and the work per call. A linear recurrence that makes one constant-work call per level takes O(n) time and O(n) call-stack space. Balanced divide-and-conquer can use O(log n) stack depth. Repeated recursive subproblems may take exponential time unless they are avoided or cached.

## Decisions and pitfalls

Name the base case, the quantity that shrinks, and what each call returns. Check that every possible input reaches a base case. Count both the work and the maximum active call depth. Python does not optimize tail recursion, so a mathematically terminating function can still fail on a sufficiently large input. Avoid changing the interpreter's recursion limit as a substitute for an appropriate iterative design.

## Practice steps

1. Trace the sum from one through n and label each call's argument and returned value.
2. Generate subsets recursively, identifying the include and exclude decisions at every position.
3. Compare recursion depth and output size for a tiny input and a much larger input before choosing a recursive design.

## Further reading

[AlgoMaster recursion fundamentals](https://algomaster.io/learn/dsa/recursion-fundamentals) offers another introduction to base cases and recursive structure.
