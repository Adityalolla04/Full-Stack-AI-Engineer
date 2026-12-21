"""Map a fake session object to SQLite and apply an in-memory schema migration."""
from dataclasses import dataclass
import sqlite3


@dataclass
class StudySession:
    session_id: str
    title: str
    visibility: str = "private"


def save_session(connection, session):
    connection.execute(
        "INSERT INTO study_sessions(id, title, visibility) VALUES (?, ?, ?)",
        (session.session_id, session.title, session.visibility),
    )


def main():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE schema_version (version INTEGER NOT NULL);
        INSERT INTO schema_version VALUES (1);
        CREATE TABLE study_sessions (id TEXT PRIMARY KEY, title TEXT NOT NULL);
        INSERT INTO study_sessions VALUES ('old-1', 'Review notes');
    """)
    version = db.execute("SELECT version FROM schema_version").fetchone()[0]
    if version == 1:
        db.execute("ALTER TABLE study_sessions ADD COLUMN visibility TEXT NOT NULL DEFAULT 'private'")
        db.execute("UPDATE schema_version SET version = 2")
    save_session(db, StudySession("new-1", "Practice APIs"))
    print("Schema version:", db.execute("SELECT version FROM schema_version").fetchone()[0])
    print("Mapped and migrated rows:", db.execute("SELECT id, title, visibility FROM study_sessions ORDER BY id").fetchall())
    db.close()


if __name__ == "__main__":
    main()
