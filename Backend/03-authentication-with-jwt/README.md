# Authentication with JWT

[Back to Backend](../README.md)

## What it is

A JSON Web Token is a compact, signed format for carrying claims between parties. Claims may identify a subject, intended audience, issuer, and expiration time. A token is not automatically encrypted: anyone who can read a typical signed token may inspect its claims, so secrets and sensitive personal data do not belong in its payload.

## How it works

In a real deployment, a trusted identity system issues a token and a receiving service verifies its cryptographic signature with an approved library and trusted key material. The service must also validate issuer, audience, expiry, and application-specific authorization rules. A valid signature shows that trusted signing material produced the token; it does not authorize access to every resource.

## Why and when to use it

Signed tokens can support verification across services without a shared session lookup on every request. Their lifetime and revocation model need care: a stolen token may remain usable until expiry, while key rotation and claim design require operational discipline. Server-side sessions can be easier to revoke. Choose based on trust boundaries and revocation needs, not fashion.

## Common failure modes

Mistakes include trusting decoded claims without signature verification, accepting the wrong issuer or audience, ignoring expiry, using exposed keys, and confusing authentication with authorization. Storing bearer tokens where scripts or logs can read them increases exposure. Hand-written token parsers and cryptographic verifiers are not appropriate for production; use a maintained standards-compliant library and established identity provider.

## Study Session API scenario

A learner signs into the Study Session API and receives an identity token from a trusted identity service. The API verifies it, extracts the learner identity, then separately checks whether the requested session belongs to that learner. The neighboring offline script checks fake claims only: it does not create, parse, or verify a JWT and must not be used or adapted as a production verifier.

## Practice steps

1. List the token claims the API should validate and explain why each matters.
2. Separate identity verification from the session-ownership authorization check.
3. Describe a safe response to expiry and a plan for signing-key rotation.
4. Run the policy-only example and identify the security checks it intentionally omits.

## Offline teaching example

Read this guide, then run the neighboring [jwt_authentication.py](jwt_authentication.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
