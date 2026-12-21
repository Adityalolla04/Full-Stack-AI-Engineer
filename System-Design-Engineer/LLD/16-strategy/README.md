# Strategy

[Back to LLD](../README.md) · [Runnable example](strategy.py)

## Concept

Strategy represents interchangeable algorithms behind a common input/output contract. A caller delegates a decision or operation to the selected strategy instead of embedding every variation in conditional branches. Strategies may be objects, functions, or modules; the important point is a clear boundary and behavior that callers can swap.

## When it helps

Use strategy when a behavior has several real alternatives selected by configuration, context, or policy, such as ranking, pricing, or retry rules. It improves testability when each algorithm can be checked independently. If there is only one behavior and no expected variation, a direct function is simpler than a strategy hierarchy.

## Design decisions and trade-offs

Define what every strategy receives and guarantees, including ordering, errors, and side effects. Keep selection outside the algorithm where possible, and make fallback behavior explicit. Functions can be enough for stateless strategies; classes suit algorithms with configuration or dependencies. Avoid type checks that cause callers to depend on concrete strategy details.

## Failure modes

Overengineering a single implementation adds files and indirection without improving changeability. Inconsistent contracts can make switching strategies break callers. Selection logic scattered across the application recreates the original conditional problem, while an implicit default may conceal that the requested strategy is unsupported.

## Example: search ranking

An assistant can rank candidate documents by keyword score or by a vector-similarity score. Both strategies accept the same query and candidate set and return ordered document IDs with scores. The search service selects a ranking policy from configuration; result formatting does not need to know how ranking was computed.

## Practice prompts

Define a common contract for keyword and semantic ranking. What must remain consistent in the output, how should an unavailable strategy be reported, and would a pair of functions be sufficient instead of strategy classes?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/strategy). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
