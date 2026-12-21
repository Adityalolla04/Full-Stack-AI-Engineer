# Secrets Management

[Back to DevOps](../README.md) · [Offline Python example](secrets_management.py)

## In plain language

A secret is sensitive data such as a password, API token, private key, or signing credential. Secrets management controls how those values are created, stored, delivered, used, audited, and rotated. The goal is to make the value available only to an authorized workload for the shortest practical time.

## How it works and where it helps

A workload should identify itself, request only the secret it needs, receive it through a protected channel, and avoid exposing it in logs or diagnostics. A secrets manager can provide access policy, encryption, version history, audit records, and rotation workflows. Short-lived credentials and workload identity can reduce the need to distribute long-lived keys.

Secrets management is essential when applications depend on credentials or signing material. It complements, rather than replaces, least privilege, secure transport, incident response, and careful data handling. A secret that has been committed should be treated as exposed and rotated; deleting the visible file is not sufficient.

## Trade-offs and failure modes

Central stores introduce availability and policy dependencies. Overly broad access, stale credentials, accidental logging, and secrets copied into build artifacts are common risks. Rotation can break clients that cache values or cannot accept overlapping versions. Encryption at rest alone does not protect a value from a process that is already authorized to read it.

## Practice

1. Follow the sample reference through its fake authorization check without handling any real credential.
2. Explain why storing a secret in source control or an image layer is risky even if a later commit removes it.
3. Design a rotation sequence that allows a service to move from one version to another without downtime.
4. Identify where logs, crash reports, and environment dumps could accidentally reveal sensitive values.

## Offline example

The [Python simulation](secrets_management.py) uses secret names and access decisions only; it contains no credential values and stores no secret. It demonstrates authorization and redaction in memory without connecting to a vault or cloud service.
