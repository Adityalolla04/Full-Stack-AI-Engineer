# Trees and Binary Search Trees

[Back to the DSA track](../README.md) · [Run the trees and BST example](trees_and_bst.py)

## Concept

A tree is a hierarchy of nodes connected by parent-child relationships. A binary tree has at most two children per node. A binary search tree adds an ordering rule: values in the left subtree satisfy a lower range and values in the right subtree satisfy an upper range. The condition applies to every descendant, not only to immediate children.

Preorder, inorder, and postorder traversals differ in when a node is processed relative to its children. Level-order traversal uses a queue to visit nodes by depth. Inorder traversal of a valid binary search tree visits values in sorted order, but that fact alone does not mean every tree is balanced.

## When to use it

Trees model hierarchical data, such as expression structure or nested categories. A binary search tree supports ordered lookup, insertion, and range queries when it remains suitably balanced. Use a heap when only the highest- or lowest-priority item is needed repeatedly; a heap does not provide full search-tree ordering.

## Complexity

Traversing a tree with n nodes takes O(n) time. A recursive traversal uses O(h) call-stack space, where h is the tree height; breadth-first traversal can use O(w) queue space for maximum width w. Search in a balanced BST takes O(log n), but an unbalanced or skewed BST can take O(n). Validating ordering bounds visits each node once, so it takes O(n) time and O(h) recursive space.

## Decisions and pitfalls

Carry the allowable lower and upper bounds through the entire tree when validating a BST. Checking only parent-child comparisons misses deeper violations. Decide how duplicates are handled and make the bound rules consistent with that policy. Account for a skewed tree, which can make recursive depth linear, and do not assume balancing unless the structure explicitly guarantees it.

## Practice steps

1. Validate a BST using inherited lower and upper bounds, including a value that violates an ancestor's constraint several levels below.
2. Find a tree's height and compare the recursive traversal with a level-order traversal.
3. Test an empty tree, a single node, a balanced tree, and a long chain of nodes.

## Further reading

[AlgoMaster BST introduction](https://algomaster.io/learn/dsa/bst-introduction) discusses ordering and search-tree operations.
