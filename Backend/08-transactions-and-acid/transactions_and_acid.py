"""Demonstrate atomic seat reservation with a temporary in-memory SQLite DB."""
import sqlite3


def enroll(connection, session_id, learner_id):
    connection.execute("BEGIN")
    try:
        row = connection.execute(
            "SELECT seats_left FROM capacity WHERE session_id = ?", (session_id,)
        ).fetchone()
        if row is None or row[0] <= 0:
            connection.rollback()
            return False
        connection.execute(
            "UPDATE capacity SET seats_left = seats_left - 1 WHERE session_id = ?", (session_id,)
        )
        connection.execute(
            "INSERT INTO enrollments(session_id, learner_id) VALUES (?, ?)",
            (session_id, learner_id),
        )
        connection.commit()
        return True
    except sqlite3.IntegrityError:
        connection.rollback()
        return False


def main():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript("""
        CREATE TABLE capacity (session_id TEXT PRIMARY KEY, seats_left INTEGER NOT NULL);
        CREATE TABLE enrollments (
            session_id TEXT NOT NULL, learner_id TEXT NOT NULL,
            UNIQUE(session_id, learner_id)
        );
        INSERT INTO capacity VALUES ('group-1', 2);
    """)
    print("First enrollment:", enroll(db, "group-1", "learner-a"))
    before = db.execute("SELECT seats_left FROM capacity").fetchone()[0]
    print("Duplicate enrollment rejected:", not enroll(db, "group-1", "learner-a"))
    after = db.execute("SELECT seats_left FROM capacity").fetchone()[0]
    print("Seats before failed duplicate:", before, "after rollback:", after)
    print("Second learner gets remaining seat:", enroll(db, "group-1", "learner-b"))
    print("Capacity now:", db.execute("SELECT seats_left FROM capacity").fetchone()[0])
    db.close()


if __name__ == "__main__":
    main()
