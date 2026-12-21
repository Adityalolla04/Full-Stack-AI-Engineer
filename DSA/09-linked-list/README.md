# Linked List

[Back to the DSA track](../README.md) · [Run the linked list example](linked_list.py)

## Concept

A linked list is a chain of nodes. Each node stores a value and a reference to the next node; a singly linked list stores no direct index into the chain. The head reference identifies the first node, and the final node points nowhere. Unlike a dynamic array, the nodes need not occupy adjacent memory positions.

Rewiring a known node's link can be constant time, but reaching a node by position still requires walking from the head. Reversal illustrates the main care required: save the next link before redirecting the current node, or the remaining chain becomes unreachable.

## When to use it

Linked lists can be useful when an algorithm already has references to positions and must insert or remove nodes without shifting a large contiguous sequence. They also appear in pointer-manipulation exercises and some specialized structures. For general-purpose indexed collections, a Python list is usually simpler and more cache-friendly; linked lists are not automatically faster for insertion if locating the insertion point is still required.

## Complexity

Finding a value or the node at position k takes O(n) time. Inserting or removing after a known node takes O(1); finding that node may still take O(n). Reversing n links takes O(n) time and O(1) extra space iteratively. A recursive reversal uses O(n) call-stack space.

## Decisions and pitfalls

Track the head separately because it changes during reversal or a front insertion. Before changing a link, preserve any reference needed to continue traversal. Decide how to handle an empty list and whether nodes can be shared elsewhere. Cycle detection requires reasoning about node identity, not merely equal values; tests should include a self-loop as well as a multi-node cycle.

## Practice steps

1. Reverse a singly linked list iteratively while preserving every node.
2. Detect a cycle using two references that advance at different speeds, and explain why they eventually meet if a cycle exists.
3. Test an empty list, one node, several nodes, and a node that points back to itself.

## Further reading

[AlgoMaster linked list introduction](https://algomaster.io/learn/dsa/linked-list-introduction) reviews linked-list operations and trade-offs.
