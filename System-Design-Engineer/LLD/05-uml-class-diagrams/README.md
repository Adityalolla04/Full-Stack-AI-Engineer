# UML Class Diagrams

[Back to LLD](../README.md) · [Runnable example](uml_class_diagrams.py)

## Concept

A UML class diagram is a compact view of types, their key attributes and operations, and the relationships between them. Associations show links, inheritance shows specialization, and composition indicates strong whole-part ownership and lifecycle. Multiplicity states how many instances can participate in a relationship.

## When it helps

Use a class diagram to discuss a domain model, compare responsibility boundaries, or expose an ambiguous ownership rule before implementation. It is most useful when relationships and lifecycle are important. For a request flow or asynchronous system, a sequence or component diagram may communicate more than adding every implementation detail to a class diagram.

## Design decisions and trade-offs

Choose the types and relationships that answer the design question; leave getters, framework annotations, and private implementation details out unless they affect the contract. Mark multiplicities and ownership explicitly, distinguish association from composition, and keep names consistent with the domain. A diagram is a model to be checked against behavior, not a substitute for deciding transaction or persistence rules.

## Failure modes

Showing every field before agreeing on responsibilities creates visual noise. Incorrect composition implies a lifecycle guarantee the implementation may not provide. Missing multiplicities hide whether a session can contain several topics, and stale diagrams mislead reviewers when they are treated as exact code documentation.

## Example: study sessions

A `Learner` can own many `StudySession` records, while each session references one `Topic`. If deleting a learner must delete their sessions, the model can show an owned lifecycle; if topics are shared catalog data, sessions refer to topics without owning them. These choices make both multiplicity and ownership visible to the implementation team.

## Practice prompts

Draw a document-ingestion model with an upload, parser configuration, and processing attempt. Label multiplicities and ownership, then explain which relationships are associations and which one has a true owned lifecycle.

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/class-diagram). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
