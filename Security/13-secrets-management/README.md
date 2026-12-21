# Secrets Management

[Back to Security](../README.md) | [Adjacent local example: secrets_management.py](secrets_management.py)

## Explanation

Secrets include credentials and cryptographic keys that grant access or authority. Secure management covers creation, delivery, storage, access review, rotation, revocation, and incident response. A value is not safe merely because it is stored in an environment variable or an encrypted file.

## Threat model

A developer, build step, log, artifact, or compromised runtime may expose a secret to someone who should not have it. The protected assets are downstream services and data reachable through the secret.

## Defensive approach

Keep secret values out of source control and logs; inject them through a platform-approved secret manager or protected runtime configuration. Grant access only to the workload that needs it, audit reads, rotate and revoke on a schedule or incident, and use short-lived credentials where possible. The example checks only a clearly synthetic injected value and never prints it.

## Trade-offs

Managed secret systems improve policy and auditability but add availability dependencies, permissions, and operational work. Rotation can break consumers if rollout is not coordinated. Environment injection is convenient but still requires process, dump, and deployment protections.

## Failure modes

A committed secret remains exposed even after the visible line is removed; revoke it and review use. Logging a value, baking it into an image, or providing a permissive fallback can spread exposure. Encryption at rest does not help if the same broadly available identity can decrypt everything.

## Safe practice steps

1. Run the example and observe that it reports presence without revealing a value.
2. Use a local placeholder only; never copy a real service key into a demonstration, test fixture, shell history, or repository.
3. For a service you operate, document ownership, least-privilege access, rotation, revocation, and a response path for accidental disclosure.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
