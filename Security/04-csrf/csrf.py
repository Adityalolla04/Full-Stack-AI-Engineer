"""Validate a per-session CSRF token with a constant-time comparison."""

import hmac
import secrets


def csrf_token_matches(session_token, submitted_token):
    if not isinstance(session_token, str) or not isinstance(submitted_token, str):
        return False
    try:
        return hmac.compare_digest(
            session_token.encode("ascii"), submitted_token.encode("ascii")
        )
    except UnicodeEncodeError:
        return False


session_token = secrets.token_urlsafe(24)
assert csrf_token_matches(session_token, session_token)
assert not csrf_token_matches(session_token, "different synthetic value")
assert not csrf_token_matches(session_token, "synthetic \N{LATIN SMALL LETTER E WITH ACUTE}")
assert not csrf_token_matches(session_token, None)
print("Matching CSRF token accepted; unrelated token rejected.")
