"""Compare offset and cursor pagination over deterministic fake session rows."""

SESSIONS = [
    {"id": "s-001", "title": "Reading"},
    {"id": "s-002", "title": "Practice"},
    {"id": "s-003", "title": "Review"},
    {"id": "s-004", "title": "Planning"},
    {"id": "s-005", "title": "Reflection"},
]


def offset_page(rows, page_number, page_size):
    if page_number < 1 or page_size < 1:
        raise ValueError("page number and size must be positive")
    start = (page_number - 1) * page_size
    return rows[start:start + page_size], start + page_size < len(rows)


def cursor_page(rows, after_id, page_size):
    if page_size < 1:
        raise ValueError("page size must be positive")
    start = 0
    if after_id is not None:
        positions = [index for index, row in enumerate(rows) if row["id"] == after_id]
        if not positions:
            raise ValueError("cursor is not in this result set")
        start = positions[0] + 1
    page = rows[start:start + page_size]
    has_more = start + page_size < len(rows)
    next_cursor = page[-1]["id"] if page and has_more else None
    return page, next_cursor


def main():
    page, more = offset_page(SESSIONS, page_number=2, page_size=2)
    print("Offset page 2:", [row["id"] for row in page], "has_more:", more)
    first, cursor = cursor_page(SESSIONS, after_id=None, page_size=2)
    second, next_cursor = cursor_page(SESSIONS, after_id=cursor, page_size=2)
    print("Cursor pages:", [row["id"] for row in first], [row["id"] for row in second])
    print("Next cursor after second page:", next_cursor)


if __name__ == "__main__":
    main()
