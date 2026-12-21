# Prototype

[Back to LLD](../README.md) · [Runnable example](prototype.py)

## Concept

Prototype creates a new object by copying an existing, often preconfigured, instance instead of assembling it from scratch. Copying can be shallow, where nested references are shared, or deep, where nested mutable values are copied recursively. The correct behavior depends on which parts are immutable values and which represent identity or external resources.

## When it helps

Use a prototype when many objects share a complex baseline configuration that callers customize, or when construction is more expensive than copying. It can be useful for templates, simulation scenarios, and editable plans. It is not a good fit when copying would duplicate unique resources or when an ordinary constructor is already clear and cheap.

## Design decisions and trade-offs

Define which fields are copied, reset, shared, or regenerated. Deep-copy mutable collections that need independent edits; preserve references to immutable values; create new identities for domain objects; and do not duplicate open handles, clients, or locks. A named clone operation can make this policy clearer than a generic copy mechanism.

## Failure modes

A shallow copy can make two apparently independent objects share nested mutable state. A deep copy may duplicate large graphs or copy resources that cannot be safely cloned. Copying identifiers can create collisions, and hidden constructor invariants may be bypassed if the clone path does not validate the result.

## Example: study-plan templates

A learner creates a study plan from a template. The new plan receives a fresh plan ID and independent task list, while immutable topic labels may be shared. Completion state and due dates are initialized for the learner rather than copied from the template's prior use.

## Practice prompts

Specify the copy rules for cloning an editable study plan, including nested tasks, identifiers, and immutable labels. What state should be reset, and which resource would make a deep copy unsafe?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/prototype). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
