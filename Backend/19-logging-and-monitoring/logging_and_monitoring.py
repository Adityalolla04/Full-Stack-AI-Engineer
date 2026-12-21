"""Emit fake structured events and metric counts into an in-memory stream."""
import json
import logging
from collections import Counter
from io import StringIO


class SafeEventFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "level": record.levelname,
            "event": record.getMessage(),
            "session_id": getattr(record, "session_id", None),
            "outcome": getattr(record, "outcome", None),
        }
        return json.dumps(payload, sort_keys=True)


def main():
    output = StringIO()
    logger = logging.getLogger("backend_demo_observability")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = logging.StreamHandler(output)
    handler.setFormatter(SafeEventFormatter())
    logger.addHandler(handler)
    metrics = Counter()
    logger.info("study_session_created", extra={"session_id": "session-demo", "outcome": "success"})
    metrics["session_create_success"] += 1
    logger.warning("study_session_save_slow", extra={"session_id": "session-demo", "outcome": "slow"})
    metrics["session_create_slow"] += 1
    handler.flush()
    print("In-memory structured events:")
    print(output.getvalue(), end="")
    print("Fake metric counts:", dict(metrics))
    logger.removeHandler(handler)
    handler.close()
    print("No credentials, private notes, files, or monitoring service are used.")


if __name__ == "__main__":
    main()
