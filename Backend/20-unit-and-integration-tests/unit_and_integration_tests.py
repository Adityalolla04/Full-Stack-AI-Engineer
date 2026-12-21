"""Run small standard-library unit and integration tests with in-memory state."""
import unittest


def duration_seconds(minutes):
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
        raise ValueError("minutes must be a non-negative integer")
    return minutes * 60


class InMemoryStudySessionService:
    def __init__(self):
        self.sessions = {}

    def create(self, session_id, title):
        if not title.strip():
            raise ValueError("title is required")
        session = {"id": session_id, "title": title.strip()}
        self.sessions[session_id] = session
        return session

    def get(self, session_id):
        return self.sessions.get(session_id)


class UnitTests(unittest.TestCase):
    def test_duration_conversion(self):
        self.assertEqual(duration_seconds(25), 1500)

    def test_invalid_duration_is_rejected(self):
        with self.assertRaises(ValueError):
            duration_seconds(True)


class IntegrationTests(unittest.TestCase):
    def test_create_then_retrieve_session(self):
        service = InMemoryStudySessionService()
        created = service.create("s-demo", "  Review notes  ")
        loaded = service.get("s-demo")
        self.assertEqual(created, loaded)
        self.assertEqual(loaded["title"], "Review notes")


def main():
    suite = unittest.TestSuite()
    loader = unittest.defaultTestLoader
    suite.addTests(loader.loadTestsFromTestCase(UnitTests))
    suite.addTests(loader.loadTestsFromTestCase(IntegrationTests))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
