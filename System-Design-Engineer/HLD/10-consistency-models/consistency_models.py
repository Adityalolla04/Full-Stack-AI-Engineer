"""Contrast an eventually consistent read with a session read-your-writes path."""


def read_note(primary, follower, session_requires_fresh):
    if session_requires_fresh:
        return primary
    return follower


def main():
    primary = {"note-4": "revision-2"}
    follower = {"note-4": "revision-1"}
    print("Other reader:", read_note(primary["note-4"], follower["note-4"], False))
    print("Editing session:", read_note(primary["note-4"], follower["note-4"], True))


if __name__ == "__main__":
    main()
