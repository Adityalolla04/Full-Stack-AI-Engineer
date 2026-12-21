# SOLID Principles

[Back to LLD](../README.md) · [Runnable example](solid_principles.py)

## Concept

SOLID is a set of design principles for keeping object-oriented code changeable as requirements evolve. Single responsibility asks for cohesive reasons to change; open/closed favors adding behavior through stable extension points; Liskov substitution requires subtypes to honor the behavior callers expect; interface segregation keeps contracts focused; dependency inversion points policy toward abstractions rather than low-level details.

## When it helps

Use these principles when a component has unrelated responsibilities, changes repeatedly force edits across many callers, or tests cannot isolate a dependency. They are diagnostic questions rather than a mandate for one class per sentence. A direct, small implementation may be better than adding an abstraction for a variation that does not exist.

## Design decisions and trade-offs

Apply the principle that addresses the current source of change. Splitting responsibilities can improve cohesion but add coordination. Extension points can reduce edits to stable code but make behavior harder to follow. Subclasses must preserve preconditions, postconditions, and invariants, not just match method signatures. Keep interfaces as small as actual callers need, and inject dependencies at the boundary where variation or testing benefits.

## Failure modes

Treating SOLID as a scorecard produces needless interfaces, factories, and indirection. A subclass that rejects inputs accepted by its base violates substitutability. Splitting a service into many classes can scatter one cohesive rule, while overly broad interfaces force clients to depend on methods they never use.

## Example: message sending

An all-purpose account service validates users, formats email, sends through a provider, and records delivery. Separate account policy from message delivery, and let a focused `EmailTransport` contract be implemented by the provider client or a test fake. The abstraction earns its place because provider choice and external I/O vary; the account rule remains independent of delivery mechanics.

## Practice prompts

Review a service that validates enrollment, emails a receipt, and writes analytics. Which reasons to change belong together, what behavior must an alternative transport preserve, and which interface methods should each caller actually receive?

## Reference

[Reading reference; supplementary original study notes](https://blog.algomaster.io/p/solid-principles-explained-with-code). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
