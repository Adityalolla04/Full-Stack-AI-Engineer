# Tries

[Back to the DSA track](../README.md) · [Run the tries example](tries.py)

## Concept

A trie stores strings by sharing nodes for common prefixes. Each edge represents a character, and following a word's characters leads to a node that marks whether the complete word is present. The marker is important: a node can represent a valid prefix without representing a stored word.

Unlike checking every stored string from its beginning, a trie follows only the query's characters. The structure can also enumerate words below a prefix node, which makes it useful for prefix suggestions and dictionary lookups.

## When to use it

Use a trie when a collection needs frequent prefix queries, autocomplete, or word searches that share many leading characters. A set of strings may be simpler and more memory-efficient for exact membership alone. For a small number of prefix queries, scanning all words may be preferable to building and storing a trie.

## Complexity

Insertion, exact lookup, and prefix lookup take O(L) time for a word or prefix of length L, independent of the number of stored words aside from child-map operations. Storage is proportional to the number of distinct prefix nodes, at most the total number of characters across inserted words. Each node's child mapping and any retained result list contribute additional memory.

## Decisions and pitfalls

Separate the end-of-word marker from the existence of children. Otherwise, a prefix can be mistaken for a complete word. Decide how case, punctuation, and Unicode normalization should be handled before insertion. A trie can consume substantial memory when words share few prefixes; limit suggestion results and order them deliberately if predictable output matters.

## Practice steps

1. Insert several words and implement exact-word and prefix queries as separate operations.
2. Return a limited set of suggestions for a prefix, including a prefix that is itself a complete word.
3. Test an empty prefix, a missing branch, duplicate insertion, and words where one is a prefix of another.

## Further reading

[AlgoMaster tries introduction](https://algomaster.io/learn/dsa/tries-introduction) introduces common trie use cases.
