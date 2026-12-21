"""Demonstrate local OAuth state and PKCE consistency checks."""

import base64
import hashlib
import hmac
import secrets


def pkce_s256(verifier):
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")


state = secrets.token_urlsafe(24)
verifier = secrets.token_urlsafe(32)
expected_challenge = pkce_s256(verifier)
returned_state = state
assert hmac.compare_digest(state, returned_state)
assert hmac.compare_digest(expected_challenge, pkce_s256(verifier))
assert not hmac.compare_digest(state, "different synthetic state")
print("Local state and PKCE checks pass; no authorization server is contacted.")
