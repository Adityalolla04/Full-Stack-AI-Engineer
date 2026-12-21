# Abstract Factory

[Back to LLD](../README.md) · [Runnable example](abstract_factory.py)

## Concept

An abstract factory creates a family of related objects through a set of product interfaces. A concrete factory represents one variant or environment and creates products that are intended to work together. Unlike a factory that selects one object, it controls coordinated choices across several product types.

## When it helps

Use this pattern when a design has multiple coherent families whose parts must be compatible and the application needs to switch families as a unit. Examples include cloud-provider clients or UI themes with several related widgets. If only one object varies, a simple factory or strategy is easier to understand.

## Design decisions and trade-offs

Define the product interfaces and the combinations that are valid, then make each concrete factory create a complete family. Adding a new family should be localized, but adding a new product type may require changing every factory. Keep construction configuration separate from runtime behavior and validate that related clients share credentials, model versions, or protocol settings where required.

## Failure modes

The pattern adds several interfaces and implementations, so using it for one independent object is needless complexity. A factory can accidentally mix incompatible products or conceal incompatible versions. If every product family has unrelated variation, the abstraction may force artificial coupling instead of representing a true family.

## Example: AI provider families

A provider factory creates a tokenizer, embedding client, and generator configured for the same provider account and compatible model family. The assistant receives one factory at startup, so it cannot accidentally combine an embedding vector space from one provider with a retrieval index or generator that expects another format.

## Practice prompts

Model two provider families and identify the compatibility constraints between their tokenizer, embedding, and generation products. Which new product addition would make this pattern cumbersome, and when should the design use a simple factory instead?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/lld/abstract-factory). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
