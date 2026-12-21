"""Validate fake request data and return field errors without changing state."""

MAX_MINUTES = 240
MAX_NOTES_LENGTH = 2000


def validate_session_payload(payload):
    if not isinstance(payload, dict):
        return {}, {"request": "must be an object"}
    cleaned = {}
    errors = {}
    title = payload.get("title")
    if not isinstance(title, str) or not title.strip():
        errors["title"] = "must be a non-empty string"
    elif len(title.strip()) > 120:
        errors["title"] = "must be at most 120 characters"
    else:
        cleaned["title"] = title.strip()
    minutes = payload.get("minutes")
    if isinstance(minutes, bool) or not isinstance(minutes, int) or not 1 <= minutes <= MAX_MINUTES:
        errors["minutes"] = f"must be an integer from 1 to {MAX_MINUTES}"
    else:
        cleaned["minutes"] = minutes
    notes = payload.get("notes", "")
    if not isinstance(notes, str) or len(notes) > MAX_NOTES_LENGTH:
        errors["notes"] = f"must be text up to {MAX_NOTES_LENGTH} characters"
    else:
        cleaned["notes"] = notes
    return cleaned, errors


def main():
    samples = [
        {"title": "Focused review", "minutes": 30, "notes": "Chapter 2"},
        {"title": "   ", "minutes": True, "notes": ""},
    ]
    for payload in samples:
        cleaned, errors = validate_session_payload(payload)
        print({"accepted": not errors, "value": cleaned, "errors": errors})
    print("Validation does not replace authentication, authorization, or database constraints.")


if __name__ == "__main__":
    main()
