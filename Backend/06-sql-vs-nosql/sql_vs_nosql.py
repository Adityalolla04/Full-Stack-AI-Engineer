"""Compare a relational join with nested fake documents; SQLite is memory-only."""
import sqlite3


def main():
    connection = sqlite3.connect(":memory:")
    connection.executescript("""
        CREATE TABLE learners (id TEXT PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE study_sessions (id TEXT PRIMARY KEY, learner_id TEXT NOT NULL, title TEXT NOT NULL);
        INSERT INTO learners VALUES ('learner-1', 'Avery');
        INSERT INTO study_sessions VALUES ('session-1', 'learner-1', 'Review notes');
    """)
    relational = connection.execute(
        "SELECT learners.name, study_sessions.title FROM learners "
        "JOIN study_sessions ON learners.id = study_sessions.learner_id"
    ).fetchall()
    documents = [{"learner": {"id": "learner-1", "name": "Avery"},
                  "sessions": [{"id": "session-1", "title": "Review notes"}]}]
    document_result = [(doc["learner"]["name"], item["title"])
                       for doc in documents for item in doc["sessions"]]
    print("Relational join:", relational)
    print("Nested document read:", document_result)
    print("Both models fit different query and update patterns; this tiny example measures neither.")
    connection.close()


if __name__ == "__main__":
    main()
