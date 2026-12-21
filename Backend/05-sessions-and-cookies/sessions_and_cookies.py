"""Model server-side sessions and cookie policy without creating browser cookies."""


class SessionStore:
    def __init__(self):
        self.records = {}
        self.counter = 0

    def create(self, learner_id):
        self.counter += 1
        session_id = f"demo-session-{self.counter}"
        self.records[session_id] = {"learner_id": learner_id, "active": True}
        return session_id

    def rotate(self, old_id, learner_id):
        self.records.pop(old_id, None)
        return self.create(learner_id)

    def resolve(self, session_id):
        return self.records.get(session_id)

    def logout(self, session_id):
        return self.records.pop(session_id, None) is not None


def main():
    store = SessionStore()
    anonymous_id = store.create("anonymous")
    authenticated_id = store.rotate(anonymous_id, "learner-demo")
    cookie_policy = {"HttpOnly": True, "Secure": True, "SameSite": "Lax", "Path": "/"}
    print("Old identifier after login:", store.resolve(anonymous_id))
    print("New session:", store.resolve(authenticated_id))
    print("Example cookie attributes:", cookie_policy)
    store.logout(authenticated_id)
    print("After logout:", store.resolve(authenticated_id))
    print("DEMO ONLY: identifiers and attributes are illustrative, not browser or production security code.")


if __name__ == "__main__":
    main()
