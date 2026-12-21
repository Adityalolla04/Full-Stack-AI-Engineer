# Stack and Queue

[Back to the DSA track](../README.md) · [Run the stack and queue example](stack_and_queue.py)

## Concept

A stack follows last in, first out: the most recently added item is removed first. A queue follows first in, first out: the oldest waiting item is served first. These orderings make the structures useful for different kinds of pending work, not simply alternative containers.

Stacks naturally model nested or deferred work, such as matching brackets or remembering a path to return from. Queues model arrival order and are central to breadth-first search. Python's list supports efficient stack operations at its end; a deque from the standard library supports efficient additions and removals at either end for queue behavior.

## When to use it

Use a stack when the latest unresolved item must be handled first, such as parsing nested delimiters or traversing depth-first. Use a queue when items must be processed in arrival order, including level-order tree traversal and unweighted graph exploration. If a task needs random access or priority-based removal, a list or heap may be a better match.

## Complexity

Appending to and removing from the end of a Python list are amortized O(1), so a full stack pass is usually O(n). Deque insertion and removal at either end are O(1), so processing n queued items is O(n). Removing the first element from a regular list costs O(n) due to shifting, making a repeated list-based queue potentially O(n squared).

## Decisions and pitfalls

Choose the operation order to match the required service discipline. For bracket validation, every closing symbol must match the most recent unmatched opening symbol. For queues, avoid front-removal from a list in a loop. Consider what empty removal should mean, and distinguish an empty queue from a stored false-like value. Include mismatched, extra, and missing delimiters in tests.

## Practice steps

1. Validate nesting for multiple bracket types, including mismatched pairs and leftover openings.
2. Simulate a queue using two stacks and explain when incoming items must be transferred.
3. Compare a list-backed queue with a deque-backed queue and estimate the total cost of serving many entries.

## Further reading

[AlgoMaster stack introduction](https://algomaster.io/learn/dsa/stack-introduction) is an optional companion explanation.
