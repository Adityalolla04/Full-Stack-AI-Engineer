# Machine Coding

[Back to LLD](../README.md) · [Runnable example](machine_coding.py)

## Concept

Machine-coding exercises evaluate whether a bounded set of requirements can be turned into a clear, working component under a time limit. The central design work is choosing a small domain model and API, implementing the main behavior end to end, and covering rules and edge cases with focused tests. Pattern count and line count are not measures of design quality.

## When it helps

Use this format to practice translating an interview prompt into a deliverable design with limited time and incomplete detail. It develops requirement clarification, interface design, prioritization, and communication. It differs from HLD: the emphasis is on object/API/component behavior, not on distributing a production architecture across machines.

## Design decisions and trade-offs

Ask about inputs, outputs, constraints, and error behavior; identify core entities and invariants; then choose a small public API and implement a vertical slice. Keep persistence and concurrency assumptions explicit. Reserve time for edge cases such as duplicate IDs, invalid transitions, empty collections, and failure responses. Add abstractions only when they clarify a real variation.

## Failure modes

Designing a large framework before one use case works leaves core behavior untested. Unclear IDs and state transitions produce inconsistent APIs, while ignoring failure behavior makes happy-path tests misleading. Conversely, rushing into code without agreeing on requirements can lock the design into the wrong data model.

## Example: task scheduler

A task scheduler accepts tasks with unique IDs, priorities, and status changes. A small design can define task creation, retrieval, and cancellation, while a scheduler policy selects the next eligible task. Duplicate IDs and cancellation after completion receive explicit outcomes, and tests focus on those rules before adding persistence or parallel workers.

## Practice prompts

Plan a 90-minute task-manager exercise by writing acceptance cases for duplicate IDs, priority ordering, cancellation, and completed tasks. What is the smallest coherent API, and which concurrency or persistence assumptions should be stated rather than built speculatively?

## Reference

[Reading reference; supplementary original study notes](https://blog.algomaster.io/p/how-to-answer-a-lld-interview-problem). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
