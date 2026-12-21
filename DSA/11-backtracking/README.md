# Backtracking

[Back to the DSA track](../README.md) · [Run the backtracking example](backtracking.py)

## Concept

Backtracking explores a tree of choices. It extends a partial answer, checks whether that state can still lead to a valid result, and abandons the branch when it cannot. After exploring one branch, it undoes its changes before considering a different choice.

The technique is a disciplined form of search, not simply recursion. A clear state representation, a completion condition, and a correctness-preserving pruning rule make the search understandable. A shared mutable path can reduce copying, but every push or other mutation must be paired with the right undo.

## When to use it

Use backtracking to enumerate combinations, permutations, paths, or assignments when choices interact and many possible candidates must be considered. It can also find one solution to a constraint problem. If the task asks only for an optimum and many branches reach the same state, dynamic programming may avoid repeated work; if a greedy choice is provably safe, it can be much faster.

## Complexity

The number of candidates can be exponential or factorial, depending on the search tree. Producing all subsets takes at least O(2^n) time because that many results exist; permutations can produce n! results. Space for the active path is commonly O(n), excluding stored output. Pruning can reduce explored states but does not generally improve the worst-case bound.

## Decisions and pitfalls

Define what one state means, which choices are legal, and exactly when a completed state should be recorded. Never prune on a guess; prove that a discarded branch cannot contain a valid answer. Restore shared state during backtracking and handle duplicate choices if duplicate outputs are not allowed. Measure the output itself when judging complexity, since emitting many answers is necessarily expensive.

## Practice steps

1. Generate all combinations of a requested size from a small set and trace the path as choices are added and removed.
2. Generate unique permutations when input values can repeat; decide how duplicate branches are skipped.
3. Add a constraint that safely prunes partial choices, then compare the results against an unpruned search on small cases.

## Further reading

[AlgoMaster backtracking introduction](https://algomaster.io/learn/dsa/backtracking-introduction) explains common search-tree patterns.
