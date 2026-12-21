"""Model a tiny partitioned event log and two independent consumer groups."""


class EventLog:
    def __init__(self):
        self.partitions = {}

    def publish(self, key, event):
        partition = sum(key.encode("utf-8")) % 2
        self.partitions.setdefault(partition, []).append(event)
        return partition

    def consume_group(self, group, partition):
        offsets = group.setdefault("offsets", {})
        offset = offsets.get(partition, 0)
        events = self.partitions.get(partition, [])
        group["offsets"][partition] = len(events)
        return events[offset:]


def main():
    log = EventLog()
    for key, event in (
        ("doc-1", "uploaded"),
        ("doc-1", "indexed"),
        ("doc-2", "uploaded"),
    ):
        print(f"Published {event} to partition {log.publish(key, event)}")
    indexer = {}
    analytics = {}
    for partition in sorted(log.partitions):
        print("Indexer reads:", log.consume_group(indexer, partition))
        print("Analytics reads:", log.consume_group(analytics, partition))


if __name__ == "__main__":
    main()
