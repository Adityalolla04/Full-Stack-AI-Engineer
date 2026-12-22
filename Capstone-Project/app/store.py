"""SQLite storage. Every query is scoped by customer so packs cannot see each other."""

from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from .pipeline import Result

SCHEMA = """
CREATE TABLE IF NOT EXISTS requests (
    id            INTEGER PRIMARY KEY,
    customer      TEXT NOT NULL,
    external_id   TEXT,
    contact       TEXT NOT NULL,
    text          TEXT NOT NULL,
    team          TEXT NOT NULL,
    outcome       TEXT NOT NULL CHECK (outcome IN ('urgent', 'drafted', 'needs_human')),
    reason        TEXT NOT NULL,
    draft         TEXT NOT NULL,
    sources       TEXT NOT NULL,
    drafter       TEXT NOT NULL,
    status        TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected')),
    final_reply   TEXT,
    delivery      TEXT NOT NULL DEFAULT 'none' CHECK (delivery IN ('none', 'sending', 'sent', 'failed')),
    created_at    TEXT NOT NULL,
    reviewed_at   TEXT,
    UNIQUE (customer, external_id)
);
CREATE INDEX IF NOT EXISTS requests_queue ON requests (customer, status, id);
"""


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Store:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        with self.connect() as db:
            db.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        """One short-lived connection per call: commit on success, roll back on error."""
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def as_dict(row: sqlite3.Row | None) -> dict | None:
        return None if row is None else {**dict(row), "sources": json.loads(row["sources"])}

    def add(self, customer: str, contact: str, external_id: str | None, result: Result) -> tuple[dict, bool]:
        """Return (request, created). The same external_id twice returns the first request."""
        with self.connect() as db:
            cursor = db.execute(
                """INSERT INTO requests (customer, external_id, contact, text, team, outcome, reason,
                                         draft, sources, drafter, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT (customer, external_id) DO NOTHING""",
                (customer, external_id, contact, result.text, result.team, result.outcome, result.reason,
                 result.draft, json.dumps(result.sources), result.drafter, now()),
            )
            if cursor.rowcount:
                row = db.execute("SELECT * FROM requests WHERE id = ?", (cursor.lastrowid,)).fetchone()
                return self.as_dict(row), True
        return self.find_external(customer, external_id), False

    def find_external(self, customer: str, external_id: str) -> dict | None:
        with self.connect() as db:
            return self.as_dict(db.execute(
                "SELECT * FROM requests WHERE customer = ? AND external_id = ?",
                (customer, external_id)).fetchone())

    def get(self, customer: str, request_id: int) -> dict | None:
        with self.connect() as db:
            return self.as_dict(db.execute(
                "SELECT * FROM requests WHERE customer = ? AND id = ?", (customer, request_id)).fetchone())

    def queue(self, customer: str, status: str, limit: int = 100) -> list[dict]:
        """Urgent, then undrafted, then drafted; oldest first within each.

        Undrafted requests come before routine drafts on purpose: if the urgent phrase list
        misses something serious, it usually lands here and is still read early.
        """
        with self.connect() as db:
            rows = db.execute(
                """SELECT * FROM requests WHERE customer = ? AND status = ?
                   ORDER BY CASE outcome WHEN 'urgent' THEN 0 WHEN 'needs_human' THEN 1 ELSE 2 END, id
                   LIMIT ?""", (customer, status, limit)).fetchall()
        return [self.as_dict(r) for r in rows]

    def review(self, customer: str, request_id: int, status: str, reply: str | None) -> bool:
        """Only a pending request can be reviewed, so two clicks cannot send two replies."""
        with self.connect() as db:
            return db.execute(
                """UPDATE requests SET status = ?, final_reply = ?, reviewed_at = ?, delivery = ?
                   WHERE customer = ? AND id = ? AND status = 'pending'""",
                (status, reply, now(), "sending" if status == "approved" else "none",
                 customer, request_id)).rowcount == 1

    def claim_retry(self, customer: str, request_id: int) -> bool:
        with self.connect() as db:
            return db.execute(
                "UPDATE requests SET delivery = 'sending' WHERE customer = ? AND id = ? AND delivery = 'failed'",
                (customer, request_id)).rowcount == 1

    def set_delivery(self, request_id: int, delivery: str) -> None:
        with self.connect() as db:
            db.execute("UPDATE requests SET delivery = ? WHERE id = ?", (delivery, request_id))

    def recover_interrupted(self) -> None:
        """A crash mid-send leaves 'sending'. Show it as failed so a person can retry."""
        with self.connect() as db:
            db.execute("UPDATE requests SET delivery = 'failed' WHERE delivery = 'sending'")

    def metrics(self, customer: str) -> dict:
        with self.connect() as db:
            row = db.execute(
                """SELECT count(*) AS total,
                          coalesce(sum(status = 'pending'), 0) AS pending,
                          coalesce(sum(outcome = 'urgent'), 0) AS urgent,
                          coalesce(sum(outcome = 'drafted'), 0) AS drafted,
                          coalesce(sum(outcome = 'drafted' AND status != 'pending'), 0) AS drafts_reviewed,
                          coalesce(sum(outcome = 'drafted' AND status = 'approved' AND final_reply = draft), 0)
                              AS drafts_unchanged,
                          coalesce(sum(delivery = 'failed'), 0) AS delivery_failed
                   FROM requests WHERE customer = ?""", (customer,)).fetchone()
        return dict(row)
