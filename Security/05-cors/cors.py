"""Apply an exact origin allowlist without making network requests."""

from urllib.parse import urlsplit

ALLOWED_ORIGINS = {"https://app.example.test"}


def origin_is_allowed(origin):
    if not isinstance(origin, str):
        return False
    try:
        parsed = urlsplit(origin)
    except (TypeError, ValueError):
        return False
    if parsed.scheme != "https" or not parsed.netloc:
        return False
    if parsed.username is not None or parsed.password is not None:
        return False
    if parsed.path or parsed.query or parsed.fragment:
        return False
    return origin in ALLOWED_ORIGINS


assert origin_is_allowed("https://app.example.test")
assert not origin_is_allowed("https://preview.example.test")
assert not origin_is_allowed("https://app.example.test/")
assert not origin_is_allowed(None)
print("Exact trusted origin accepted; unlisted and non-origin values denied.")
