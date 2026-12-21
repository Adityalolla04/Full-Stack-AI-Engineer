"""Accept only a small, explicitly defined slug format."""

import re

SLUG_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]{0,31}")


def is_valid_slug(value):
    return isinstance(value, str) and SLUG_PATTERN.fullmatch(value) is not None


assert is_valid_slug("release-notes-2")
assert not is_valid_slug("Release notes")
assert not is_valid_slug("x" * 33)
print("Valid synthetic slug accepted; malformed and oversized values rejected.")
