# LLD

Low-level design turns a component's responsibilities into explicit objects, APIs, and state transitions. Begin with the behavior callers need and the invariants the component must preserve; choose the smallest set of collaborators and contracts that can deliver that behavior. A good design makes invalid operations difficult to express and makes likely changes local rather than scattering conditionals through the system.

The concepts below cover object-oriented fundamentals, design principles, object creation and structural patterns, behavior coordination, concurrency, and timed implementation exercises. Use a pattern when it removes a real coupling or clarifies behavior, not simply because a design can be described by a pattern name. Each topic page connects its trade-offs to a small runnable example and suggests focused practice.

## Concept index

1. [OOP Pillars](01-oop-pillars/README.md)
2. [SOLID Principles](02-solid-principles/README.md)
3. [DRY KISS YAGNI](03-dry-kiss-yagni/README.md)
4. [Composition over Inheritance](04-composition-over-inheritance/README.md)
5. [UML Class Diagrams](05-uml-class-diagrams/README.md)
6. [Singleton](06-singleton/README.md)
7. [Factory](07-factory/README.md)
8. [Abstract Factory](08-abstract-factory/README.md)
9. [Builder](09-builder/README.md)
10. [Prototype](10-prototype/README.md)
11. [Adapter](11-adapter/README.md)
12. [Decorator](12-decorator/README.md)
13. [Facade](13-facade/README.md)
14. [Proxy](14-proxy/README.md)
15. [Observer](15-observer/README.md)
16. [Strategy](16-strategy/README.md)
17. [Command](17-command/README.md)
18. [State](18-state/README.md)
19. [Thread Safety](19-thread-safety/README.md)
20. [Machine Coding](20-machine-coding/README.md)

## How to study

For each design prompt, identify the public operations, the data each operation owns, and the invariants that must hold before and after it runs. Then sketch the collaborators and their contracts, including error behavior and any lifecycle or concurrency rules. Run the adjacent example to inspect one implementation, then use the README prompts to change a requirement and reason through the consequences.
