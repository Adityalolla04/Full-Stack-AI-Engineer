"""Route synthetic domain events to independent local consumers."""


class EventBus:
    def __init__(self):
        self._events = []

    def publish(self, event):
        self._events.append(event)

    def consume(self, event_type, handler):
        matching = [event for event in self._events if event["type"] == event_type]
        for event in matching:
            handler(event)


def main():
    bus = EventBus()
    effects = []
    bus.publish({"type": "DocumentUploaded", "document_id": "doc-8", "owner": "learner-2"})
    bus.consume(
        "DocumentUploaded", lambda event: effects.append(f"index:{event['document_id']}")
    )
    bus.consume(
        "DocumentUploaded", lambda event: effects.append(f"notify:{event['owner']}")
    )
    print("Independent reactions:", effects)


if __name__ == "__main__":
    main()
