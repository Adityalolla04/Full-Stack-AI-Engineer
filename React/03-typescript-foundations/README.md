# TypeScript Foundations

[Back to React](../README.md) · [Example](typescript_foundations.tsx)

## Describing the shape of an application

TypeScript adds a static type system to JavaScript. Types describe the values a function expects, the data a component receives, and the possible outcomes an operation can produce. The compiler can catch many mismatches while you work, before those mistakes reach a browser. TypeScript's types are removed when JavaScript is emitted, however, so they do not validate data arriving from a network at runtime.

Object types describe structured values such as a study session. Union types represent alternatives, for example a request that is loading, has data, or has failed. Narrowing uses checks to establish which alternative is currently available. Generics let a function or component preserve a relationship between input and output types, but unnecessary generic abstractions can make straightforward code harder to read. Let inference handle obvious local values, and add explicit types where they clarify an important boundary or public contract.

## Trust boundaries and trade-offs

Use unknown when the shape of a value is not yet established, then validate or narrow it before relying on its fields. A type assertion only tells the compiler to trust the author; it does not inspect or transform the value. This distinction matters for API responses, browser storage, and user-provided data. Runtime validation adds work and may require a schema or careful checks, but it protects the application where static types cannot.

A common mistake is widening everything to any or asserting that external data has the expected shape. Both can hide the very mistakes TypeScript is meant to reveal. At the other extreme, overly elaborate types can make ordinary changes costly; model the domain accurately without encoding every theoretical possibility.

## A session response

Imagine a request for a planner session. The response may contain a topic, duration, and start time, or the request may be pending or unsuccessful. A discriminated union can make the UI handle each state deliberately, while runtime checks ensure the server's actual payload matches the shape the application expects.

## Practice

Write down the fields and valid ranges for a session, then describe the request's possible states as distinct alternatives. Decide which values need runtime checks when they come from the server. Sketch a component's input contract and consider how narrowing would prevent reading session details from an error state. Compare your design with the adjacent example, then add a state or field relevant to your scenario.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
