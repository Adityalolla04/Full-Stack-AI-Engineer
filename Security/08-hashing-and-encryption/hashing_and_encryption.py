"""Demonstrate integrity hashing; a digest is not encryption."""

import hashlib
import hmac


def digest_matches(data, trusted_digest):
    return hmac.compare_digest(hashlib.sha256(data).digest(), trusted_digest)


sample = b"synthetic release manifest revision one"
trusted_digest = hashlib.sha256(sample).digest()
assert digest_matches(sample, trusted_digest)
assert not digest_matches(sample + b" changed", trusted_digest)
print("SHA-256 detects a changed sample when the reference digest is trusted.")
