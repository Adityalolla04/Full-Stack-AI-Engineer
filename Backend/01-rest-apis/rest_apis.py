"""A tiny REST-style resource model; no HTTP server or network is used."""
import json


class StudySessionAPI:
    def __init__(self):
        self.sessions = {"101": {"id": "101", "title": "Review notes", "minutes": 25}}
        self.next_id = 102

    def handle(self, method, path, body=None):
        if path == "/sessions":
            if method == "GET":
                return 200, list(self.sessions.values())
            if method == "POST":
                data = body or {}
                if not isinstance(data.get("title"), str) or not data["title"].strip():
                    return 400, {"error": "title_required"}
                created = {
                    "id": str(self.next_id),
                    "title": data["title"].strip(),
                    "minutes": data.get("minutes", 25),
                }
                self.next_id += 1
                self.sessions[created["id"]] = created
                return 201, created
            return 405, {"error": "method_not_allowed"}
        parts = path.strip("/").split("/")
        if len(parts) != 2 or parts[0] != "sessions":
            return 404, {"error": "resource_not_found"}
        session_id = parts[1]
        if method == "GET":
            session = self.sessions.get(session_id)
            return (200, session) if session else (404, {"error": "session_not_found"})
        if method == "PATCH":
            session = self.sessions.get(session_id)
            if session is None:
                return 404, {"error": "session_not_found"}
            if not isinstance((body or {}).get("title"), str):
                return 400, {"error": "title_required"}
            session["title"] = body["title"].strip()
            return 200, session
        if method == "DELETE":
            if self.sessions.pop(session_id, None) is None:
                return 404, {"error": "session_not_found"}
            return 204, None
        return 405, {"error": "method_not_allowed"}


def main():
    api = StudySessionAPI()
    for method, path, body in [
        ("GET", "/sessions", None),
        ("POST", "/sessions", {"title": "Practice APIs", "minutes": 30}),
        ("PATCH", "/sessions/101", {"title": "Review REST"}),
        ("DELETE", "/sessions/102", None),
    ]:
        status, response = api.handle(method, path, body)
        print(f"{method} {path} -> {status}: {json.dumps(response)}")


if __name__ == "__main__":
    main()
