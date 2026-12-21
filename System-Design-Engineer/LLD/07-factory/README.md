# Factory

[Back to LLD](../README.md) · [Runnable example](factory.py)

## Concept

A factory moves object-creation decisions out of the code that uses the objects. A simple factory selects a concrete implementation from input or configuration. Factory Method lets a subclass or creator customize which product is instantiated. Both differ from Abstract Factory, which creates a compatible family of related products.

## When it helps

Use a factory when creation involves meaningful selection, validation, configuration, or dependency assembly and callers should depend on a stable product contract. A direct constructor is clearer when there is one simple concrete type and no creation policy. Factories are especially useful at boundaries where input formats or provider choices vary.

## Design decisions and trade-offs

Decide whether selection belongs in a standalone function, a factory object, or a creator hierarchy. Keep the product contract focused and make unsupported inputs explicit. A centralized creation point prevents conditionals from spreading, but a registry or plugin system should not be added unless runtime extension is needed. Avoid mixing creation with unrelated business orchestration.

## Failure modes

If callers still branch on concrete product types after creation, the abstraction is incomplete. A factory with a long switch can become a hidden god object, while a hierarchy of creators can overcomplicate a two-option choice. Invalid configuration should fail clearly rather than silently selecting a default implementation.

## Example: file parsers

A document-ingestion service asks a parser factory for a parser based on the verified MIME type. PDF and plain-text parsers implement the same extraction contract, so the ingestion flow does not need format-specific branches. Adding a third format means registering a parser and its validation rules, not changing downstream chunking logic.

## Practice prompts

Design parser creation for PDF and text inputs. Where should unsupported types fail, and when would a factory method or plugin registry be worth the added indirection?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/factory-method). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
