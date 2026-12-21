"""Validate fake upload metadata in memory; no filesystem or S3 access occurs."""
from pathlib import PureWindowsPath

ALLOWED_TYPES = {"image/png", "application/pdf"}
MAX_BYTES = 1024


class FakeObjectStore:
    def __init__(self):
        self.objects = {}

    def upload(self, session_id, filename, content_type, content):
        if not isinstance(content, bytes) or len(content) > MAX_BYTES:
            return {"error": "invalid_or_oversized_content"}
        if content_type not in ALLOWED_TYPES:
            return {"error": "content_type_not_allowed"}
        safe_name = PureWindowsPath(filename.replace("/", "\\")).name
        if not safe_name or safe_name in {".", ".."}:
            return {"error": "invalid_filename"}
        key = f"study-sessions/{session_id}/{safe_name}"
        self.objects[key] = {"bytes": content, "content_type": content_type}
        return {"key": key, "size": len(content), "content_type": content_type}


def main():
    store = FakeObjectStore()
    fake_file = b"not-a-real-image"
    print("Accepted:", store.upload("session-demo", "worksheet.png", "image/png", fake_file))
    print("Rejected type:", store.upload("session-demo", "notes.exe", "application/octet-stream", b"fake"))
    print("Objects exist only in this process:", list(store.objects))
    print("DEMO ONLY: no credentials, S3 call, ownership check, content scan, or production control is implemented.")


if __name__ == "__main__":
    main()
