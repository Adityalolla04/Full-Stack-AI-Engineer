"""Run local authorization regression tests; no target is contacted."""

import unittest

ROLE_PERMISSIONS = {
    "reader": frozenset({"document:read"}),
    "owner": frozenset({"document:read", "document:edit", "document:delete"}),
}


def authorize(role, action):
    return action in ROLE_PERMISSIONS.get(role, frozenset())


class AuthorizationPolicyTests(unittest.TestCase):
    def test_reader_can_read(self):
        self.assertTrue(authorize("reader", "document:read"))

    def test_reader_cannot_edit(self):
        self.assertFalse(authorize("reader", "document:edit"))

    def test_unknown_role_is_denied(self):
        self.assertFalse(authorize("guest", "document:read"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
