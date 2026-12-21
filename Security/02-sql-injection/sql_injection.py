"""Use a bound parameter for a local SQLite lookup."""

import sqlite3


def find_note(connection, title):
    return connection.execute(
        "SELECT title FROM notes WHERE title = ?", (title,)
    ).fetchone()


with sqlite3.connect(":memory:") as connection:
    connection.execute("CREATE TABLE notes (title TEXT NOT NULL)")
    connection.executemany(
        "INSERT INTO notes (title) VALUES (?)",
        [("Release plan",), ("Meeting notes",)],
    )
    result = find_note(connection, "Release plan")
    assert result == ("Release plan",)
    print("Parameterized local lookup returned the expected synthetic row.")
