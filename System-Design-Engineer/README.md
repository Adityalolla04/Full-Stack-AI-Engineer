# System Design Engineer

System design moves from the shape of a complete service to the behavior of the components inside it. High-level design (HLD) is about system architecture: requirements, service boundaries, data flow, storage, traffic, and the ways a distributed system responds to load and failure. Low-level design (LLD) is about object and API design: responsibilities, contracts, state, collaboration, and the rules that make a component predictable.

- [HLD — 20 concepts](HLD/README.md)
- [LLD — 20 concepts](LLD/README.md)
LLD is easiest to apply after learning basic object-oriented programming and building a small API. HLD builds on HTTP, data modeling, and experience following a request through a complete application. In a design exercise, first make the user needs and system constraints explicit; then choose the architecture that satisfies them and refine the interfaces and component behavior that implement it.

The HLD and LLD pages explain when a concept is useful, the decisions it requires, and the problems it can introduce. Each guide includes a design task and a neighboring Python example where code helps. Carry the trade-offs into the application you are building, and record the constraints, alternatives, and failure handling behind each design choice.
