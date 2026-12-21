"""Build a defensive response-header policy with a per-response nonce."""

import secrets


def response_headers(nonce):
    return {
        "Content-Security-Policy": (
            "default-src 'self'; "
            f"script-src 'self' 'nonce-{nonce}'; "
            "object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
        ),
        "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "X-Frame-Options": "DENY",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    }


headers = response_headers(secrets.token_urlsafe(18))
assert headers["X-Content-Type-Options"] == "nosniff"
assert "object-src 'none'" in headers["Content-Security-Policy"]
assert "frame-ancestors 'none'" in headers["Content-Security-Policy"]
print(f"Built {len(headers)} defensive headers for a local response example.")
