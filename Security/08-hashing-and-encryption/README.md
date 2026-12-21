# Hashing and Encryption

[Back to Security](../README.md) | [Adjacent local example: hashing_and_encryption.py](hashing_and_encryption.py)

## Explanation

A cryptographic hash maps input to a fixed-size digest and is designed to be one-way; encryption transforms data so someone with the right key can recover it. HMAC uses a shared secret key to authenticate integrity. These tools address different goals and are not interchangeable. The example demonstrates a SHA-256 integrity comparison only.

## Threat model

An attacker may alter stored or transferred data, read data without authorization, or substitute a value and its checksum. The relevant assets include confidentiality, integrity, key material, and trust in the source of a reference digest.

## Defensive approach

Choose a well-reviewed primitive for a stated goal, use a vetted cryptographic library for encryption and authenticated encryption, and protect keys separately from the data. A bare digest detects changes only when its reference value comes from a trusted source. Use password-specific KDFs rather than a fast general hash for passwords.

## Trade-offs

Encryption introduces key storage, distribution, rotation, and recovery responsibilities. Hashing is simpler but cannot restore data and does not authenticate a message by itself. Stronger algorithms and key management can add latency and operational complexity.

## Failure modes

Treating Base64 or hashing as encryption does not protect confidentiality. Comparing data to a digest stored beside attacker-controlled data gives little assurance. Reusing keys, inventing a cipher, or using unauthenticated encryption can create integrity or disclosure risks.

## Safe practice steps

1. Run the digest comparison on the synthetic manifest and observe that a changed sample fails.
2. Write down whether a real data flow needs confidentiality, integrity, authenticity, password storage, or a combination before selecting a primitive.
3. Use an approved library and managed key process for actual sensitive data; this example contains no encryption implementation.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
