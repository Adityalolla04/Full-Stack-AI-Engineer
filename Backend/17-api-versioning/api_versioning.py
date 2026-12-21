"""Render two API contract versions from one fake internal session model."""


def render_session(session, version):
    if version == 1:
        return {"id": session["id"], "title": session["title"], "durationMinutes": session["minutes"]}
    if version == 2:
        return {"id": session["id"], "title": session["title"], "durationSeconds": session["minutes"] * 60}
    raise ValueError("unsupported API version")


def response_for(session, version):
    headers = {"Content-Type": "application/json", "API-Version": str(version)}
    if version == 1:
        headers["Deprecation"] = "planned; consult migration guidance"
    return {"status": 200, "headers": headers, "body": render_session(session, version)}


def main():
    model = {"id": "session-demo", "title": "Review notes", "minutes": 25}
    for version in (1, 2):
        print(f"Version {version}:", response_for(model, version))
    print("Both contracts are adapters over the same internal fake record.")


if __name__ == "__main__":
    main()
