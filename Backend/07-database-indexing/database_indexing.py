"""Compare a linear scan with a tiny sorted lookup index over fake sessions."""
from bisect import bisect_left, bisect_right

SESSIONS = [
    {"id": "s-1", "learner_id": "learner-a", "title": "Reading"},
    {"id": "s-2", "learner_id": "learner-b", "title": "Practice"},
    {"id": "s-3", "learner_id": "learner-a", "title": "Review"},
    {"id": "s-4", "learner_id": "learner-c", "title": "Planning"},
]


def scan_for_learner(rows, learner_id):
    return [row for row in rows if row["learner_id"] == learner_id]


def build_session_index(rows):
    index = sorted((row["learner_id"], row["id"]) for row in rows)
    rows_by_id = {row["id"]: row for row in rows}
    return index, rows_by_id


def indexed_for_learner(index, rows_by_id, learner_id):
    start = bisect_left(index, (learner_id, ""))
    end = bisect_right(index, (learner_id, "￿"))
    return [rows_by_id[session_id] for _, session_id in index[start:end]]


def main():
    expected = scan_for_learner(SESSIONS, "learner-a")
    index, rows_by_id = build_session_index(SESSIONS)
    found = indexed_for_learner(index, rows_by_id, "learner-a")
    print("Full scan matches:", expected)
    print("Sorted-index matches:", found)
    print("A real database maintains indexes, plans queries, and trades write/storage cost for reads.")


if __name__ == "__main__":
    main()
