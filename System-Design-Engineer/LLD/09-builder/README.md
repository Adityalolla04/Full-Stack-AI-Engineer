# Builder

[Back to LLD](../README.md) · [Runnable example](builder.py)

## Concept

A builder separates the stepwise assembly of a complex object from the finished object. It is helpful when an object has many optional settings, several construction stages, or invariants that should be checked together before the result is exposed. A builder is not automatically needed for a small object with a few required constructor arguments.

## When it helps

Use a builder for request specifications, query plans, or ingestion configurations that are assembled from multiple inputs. It lets callers express intent without relying on a long list of positional arguments. A fluent builder may also improve readability, but a plain named-argument constructor or validated configuration record may be simpler.

## Design decisions and trade-offs

Separate required values from optional defaults and decide whether the builder is mutable or returns a new builder at each step. Validate cross-field constraints before producing the final object, then make that object immutable when practical. Do not let partially built objects escape. The builder should assemble values, not quietly perform network calls or other side effects.

## Failure modes

An unchecked builder can produce objects missing required fields or with contradictory options. Mutable builders reused across requests can leak one caller's settings into another. Excessive fluent APIs duplicate the target object's fields and make defaults difficult to reason about; a builder that hides expensive side effects surprises callers.

## Example: ingestion configuration

An ingestion configuration requires a source and parser, with optional chunk size, overlap, and metadata filters. The builder applies defaults, checks that overlap is smaller than chunk size, and returns an immutable configuration only when valid. The worker receives a complete object and does not need to handle partially configured state.

## Practice prompts

Design a construction flow for an ingestion configuration with required source information and optional chunking settings. Which constraints can only be checked after all settings are known, and would a builder be clearer than a validated constructor?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/builder). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
