# JWT Security

[Back to Security](../README.md) | [Adjacent local example: jwt_security.py](jwt_security.py)

## Explanation

A JSON Web Token is a structured token format often used to carry signed claims. A signed JWT is generally readable by its holder; signing provides integrity, not confidentiality. Validation must include cryptographic verification and application claim policy, not just decoding a token-shaped string.

## Threat model

An attacker may supply a forged, expired, misdirected, or otherwise inappropriate token, or obtain a valid token and replay it. Protected assets include API operations and identities asserted by claims.

## Defensive approach

Use a maintained JWT library and an explicit algorithm allowlist; verify the signature, trusted key, issuer, audience, expiration, not-before, and any required token type or scope. Rotate keys safely, keep token lifetimes short, and make revocation strategy explicit. The linked example checks synthetic claims only and assumes a trusted library has already verified the signature.

## Trade-offs

Self-contained claims reduce lookup work but complicate revocation and can become stale until expiration. Short lifetimes reduce exposure but increase refresh and key-service traffic. JWTs are useful when their verification and lifecycle costs fit the system; opaque sessions may be simpler.

## Failure modes

Decoding without signature verification, trusting a token-selected algorithm, skipping issuer or audience checks, or treating claims as encrypted are serious mistakes. Sensitive claims remain visible. A signature-valid token can still be unauthorized for a particular resource.

## Safe practice steps

1. Run the local policy checks and read the example's scope limitation before applying it elsewhere.
2. In an owned application, configure a maintained library and test invalid signatures, wrong audience, expired tokens, and key rotation in isolation.
3. Never paste real tokens into source control, public tools, logs, or documentation.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
