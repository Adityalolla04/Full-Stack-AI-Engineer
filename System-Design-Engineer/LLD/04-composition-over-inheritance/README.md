# Composition over Inheritance

[Back to LLD](../README.md) · [Runnable example](composition_over_inheritance.py)

## Concept

Composition builds an object from collaborators and delegates work to them. Inheritance derives a type from a base type and reuses or specializes its behavior. Prefer composition when capabilities vary independently or need replacement at runtime; use inheritance when the subtype truly satisfies the parent contract and the relationship is part of the domain.

## When it helps

Composition is useful for policy, storage, notification, and algorithm choices that should evolve without changing the enclosing object. It makes dependencies explicit and supports focused testing. Inheritance can still be concise for a stable family of substitutable types, especially where a shared behavioral contract is central rather than incidental code reuse.

## Design decisions and trade-offs

Decide which behavior belongs to the coordinating object and which behavior deserves its own collaborator. Keep collaborators cohesive; creating a class for every tiny operation can fragment control flow. If using inheritance, define the base contract in terms of behavior and ensure overrides preserve it. Prefer dependency injection for collaborators that vary by environment or policy.

## Failure modes

Deep inheritance chains make the effective behavior hard to discover and fragile base-class changes can break descendants. Multiple inheritance can introduce ambiguous method resolution or state. Over-composition can create pass-through objects and excessive wiring, while careless inheritance can allow a subclass to violate expected invariants.

## Example: retrieval assistant

An assistant delegates document lookup to a `Retriever` and text generation to a `Generator`. A keyword retriever can be replaced with a vector retriever without changing the assistant's orchestration. The assistant does not inherit from either collaborator because it is neither kind of retriever nor generator; it combines their capabilities.

## Practice prompts

Design an assistant with two interchangeable retrieval strategies and one shared generator. Which collaborator owns ranking, and what genuine subtype relationship—if any—would justify inheritance instead?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/composition). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
