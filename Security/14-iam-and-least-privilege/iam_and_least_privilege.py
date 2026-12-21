"""Enforce a small deny-by-default role-to-action policy."""

ROLE_PERMISSIONS = {
    "viewer": frozenset({"report:read"}),
    "editor": frozenset({"report:read", "report:update"}),
}


def is_allowed(role, action):
    return action in ROLE_PERMISSIONS.get(role, frozenset())


assert is_allowed("viewer", "report:read")
assert not is_allowed("viewer", "report:update")
assert not is_allowed("unknown-role", "report:read")
print("Only explicitly granted synthetic role actions are allowed.")
