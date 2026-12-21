"""Share one validation rule without building a speculative workflow framework."""


def require_title(title):
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("title cannot be empty")
    return cleaned


def add_course(courses, title):
    courses.append(require_title(title))


def add_study_session(sessions, title):
    sessions.append(require_title(title))


def main():
    courses = []
    sessions = []
    add_course(courses, "  Distributed Systems  ")
    add_study_session(sessions, "  Read consistency notes  ")
    print("Courses:", courses)
    print("Sessions:", sessions)
    print("A shared rule needs no configurable workflow for these two operations.")


if __name__ == "__main__":
    main()
