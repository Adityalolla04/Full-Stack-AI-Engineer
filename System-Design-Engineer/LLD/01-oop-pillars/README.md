# OOP Pillars

[Back to LLD](../README.md) · [Runnable example](oop_pillars.py)

## Concept

Object-oriented design groups data and behavior behind objects with clear responsibilities. Encapsulation protects an object's invariants by controlling how its state changes. Abstraction exposes the operations callers need while hiding implementation detail. Inheritance expresses a genuine subtype relationship, and polymorphism lets different implementations satisfy the same contract.

## When it helps

These ideas help when a domain has entities with meaningful lifecycles or when implementations must be interchangeable. They are not requirements to wrap every value in a class. A small immutable record or a few pure functions can be clearer when state and behavior do not need a shared boundary.

## Design decisions and trade-offs

Decide which object owns each invariant, which behavior belongs behind its interface, and whether a subtype can honor the full contract of its parent. Polymorphism can remove caller conditionals, but too many tiny interfaces make navigation harder. Inheritance reuses behavior at the cost of tighter coupling; composition is often easier to vary. Keep public operations cohesive and avoid exposing mutable internals.

## Failure modes

Using inheritance solely for code reuse can make subclasses violate parent assumptions. An anemic object with public fields does not protect its invariants, while a “god object” that owns unrelated behavior becomes difficult to change. Excessive abstraction hides simple control flow and makes tests depend on intricate mock hierarchies.

## Example: notification delivery

An application asks a `NotificationSender` to deliver a message without knowing whether the implementation uses email or SMS. Each sender encapsulates provider details and validates its own delivery configuration. Both honor the same send contract, so callers can select a channel polymorphically; adding a new sender does not require the message workflow to inherit provider-specific behavior.

## Practice prompts

Model a library checkout operation and decide which object protects the loan limit and due-date rules. Where is polymorphism useful, and which of the four OOP ideas would add no value to this small design?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/classes-and-objects). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.

## Your existing material

See the [existing-work guide](EXISTING-WORK.md) for imported files, exact notebook sections, coverage, and limitations.
