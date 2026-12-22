"""Hand an approved reply to the customer's own system.

This is the integration point. The default writes to a file; WEBHOOK_URL posts to a
helpdesk, CRM or automation tool. The receiver should ignore a request_id it has seen.
"""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path


def deliver(request: dict, data_dir: Path) -> None:
    """Raise an exception if the reply could not be handed over."""
    message = {
        "request_id": f"{request['customer']}-{request['id']}",
        "external_id": request["external_id"],
        "contact": request["contact"],
        "team": request["team"],
        "reply": request["final_reply"],
        "sources": request["sources"],
    }
    url = os.getenv("WEBHOOK_URL")
    if not url:
        with (data_dir / "outbox.jsonl").open("a", encoding="utf-8") as outbox:
            outbox.write(json.dumps(message) + "\n")
        return
    if not url.startswith(("https://", "http://")):
        raise ValueError("WEBHOOK_URL must start with https:// or http://")
    call = urllib.request.Request(url, json.dumps(message).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(call, timeout=10):  # raises on 4xx and 5xx
        pass
