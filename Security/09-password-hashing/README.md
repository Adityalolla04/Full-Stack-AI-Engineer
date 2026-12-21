# Password Hashing

[Back to Security](../README.md) | [Adjacent local example: password_hashing.py](password_hashing.py)

## Explanation

Password hashing stores a one-way, deliberately expensive verifier rather than a recoverable password. A unique random salt makes precomputed attacks less useful and prevents identical passwords from producing identical stored hashes. Memory-hard choices such as Argon2id or scrypt are commonly preferred when available under the application policy; use a maintained password-hashing library in production.

## Threat model

If an account database is copied, an attacker can attempt guesses offline without the service rate limit. The protected asset is the user credential and, indirectly, accounts where users have reused that credential.

## Defensive approach

Use a supported password KDF with a unique random salt and parameters calibrated for the deployment. Store the algorithm and parameters with the verifier, compare through the library, rate-limit online guesses, and upgrade parameters after successful authentication. Keep any optional pepper in a separate secret-management system.

## Trade-offs

A stronger KDF consumes CPU and memory on every verification, which improves resistance to offline guessing but can be abused to exhaust resources online. Parameter tuning must fit real hardware, concurrency, and accessibility requirements.

## Failure modes

Fast hashes such as ordinary SHA-256 are inappropriate for password storage. Shared salts, weak work factors, plaintext backups, or logging entered values defeat the design. A hash is not a way to retrieve a forgotten password; recovery should use a separate secure flow.

## Safe practice steps

1. The adjacent script hashes random ephemeral bytes and prints only a status; it contains no account or password value.
2. In a local test, use your framework's maintained password API and benchmark safe parameter ranges on representative hardware.
3. Document rehash and recovery behavior, and ensure logs, fixtures, and backups do not contain real credentials.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
