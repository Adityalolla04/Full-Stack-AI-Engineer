"""An in-memory queue demonstrates acknowledgment, retry, and idempotency."""
from collections import deque
from dataclasses import dataclass


@dataclass
class Message:
    message_id: str
    action: str
    attempt: int = 0


def main():
    queue = deque([Message("notice-1", "send-study-reminder")])
    processed = set()
    effects = []
    while queue:
        message = queue.popleft()
        if message.message_id in processed:
            print("Duplicate delivery ignored:", message.message_id)
            continue
        if message.action == "send-study-reminder" and message.attempt == 0:
            print("Temporary failure; retrying:", message.message_id)
            queue.append(Message(message.message_id, message.action, message.attempt + 1))
            continue
        effects.append(message.action)
        processed.add(message.message_id)
        print("Work completed and acknowledged:", message.message_id)
    queue.append(Message("notice-1", "send-study-reminder"))
    duplicate = queue.popleft()
    if duplicate.message_id in processed:
        print("Later redelivery ignored:", duplicate.message_id)
    print("One fake side effect:", effects)
    print("Real brokers require durable storage, monitoring, and retry policy.")


if __name__ == "__main__":
    main()
