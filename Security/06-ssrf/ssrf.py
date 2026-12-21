"""Validate a URL against an outbound host allowlist; never fetch it."""

from urllib.parse import urlsplit

ALLOWED_HOSTS = {"images.example.test"}


def resource_url_is_allowed(value):
    if (
        not isinstance(value, str)
        or "\\" in value
        or any(character.isspace() for character in value)
    ):
        return False
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except (TypeError, ValueError):
        return False
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        return False
    if parsed.username is not None or parsed.password is not None:
        return False
    return port in (None, 443)


assert resource_url_is_allowed("https://images.example.test/catalog/item")
assert not resource_url_is_allowed("https://unlisted.example.test/item")
assert not resource_url_is_allowed("http://images.example.test/item")
assert not resource_url_is_allowed(None)
assert not resource_url_is_allowed("https://images.example.test /item")
print("Allowlisted HTTPS URL accepted; other destinations denied without fetching.")
