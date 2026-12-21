# Terraform

[Back to DevOps](../README.md) · [Offline Terraform example](terraform_local.tf)

## In plain language

Terraform describes infrastructure declaratively: configuration expresses what resources and relationships should exist, while Terraform compares that description with state and proposes changes. A plan is an important review boundary between writing configuration and making changes.

## How it works and where it helps

Providers translate resource declarations into operations for a target platform. Terraform records resource identities and attributes in state so later plans can compare desired and known actual values. Variables, modules, and outputs help organize reusable configurations. A reviewable plan can make infrastructure changes more predictable and auditable.

Terraform is useful for repeatable provisioning across environments and for managing resources as code. It does not remove the need to protect state, review provider behavior, or coordinate changes when several people share the same resources.

## Trade-offs and failure modes

State may contain sensitive attributes even when the source configuration does not, so backend access and encryption matter. Concurrent changes can conflict if state locking is absent. A plan can become stale, providers can behave differently across versions, and manual changes create drift. Destroy or replacement operations can remove data or interrupt service; a saved plan is not a substitute for impact review.

## Practice

1. Separate configuration, state, provider, and plan in a diagram.
2. Inspect the adjacent local-only resource and predict the kind of change a plan would show.
3. Explain why applying a plan is a separate and consequential step from formatting or validating configuration.
4. List the access and backup controls required before choosing a shared state backend.

## Offline example

The [Terraform file](terraform_local.tf) uses Terraform's built-in data resource and no cloud provider. Formatting and planning can be performed locally when Terraform is installed; do not apply it or add remote backends.
