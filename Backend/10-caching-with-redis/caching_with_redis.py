"""Simulate cache-aside and TTL expiry with an in-memory dictionary, not Redis."""


class DemoTTLCache:
    def __init__(self):
        self.entries = {}

    def get(self, key, now):
        entry = self.entries.get(key)
        if entry is None or entry[1] <= now:
            self.entries.pop(key, None)
            return None
        return entry[0]

    def set(self, key, value, now, ttl):
        self.entries[key] = (value, now + ttl)

    def invalidate(self, key):
        self.entries.pop(key, None)


def main():
    cache = DemoTTLCache()
    source = {"learner-a": {"session_count": 3}}
    source_reads = 0

    def load_summary(learner_id):
        nonlocal source_reads
        source_reads += 1
        return source[learner_id]

    key = "summary:learner-a"
    summary = cache.get(key, now=0)
    if summary is None:
        print("First lookup: cache miss")
        summary = load_summary("learner-a")
        cache.set(key, summary, now=0, ttl=10)
    print("Loaded:", summary)
    print("Second lookup is a hit:", cache.get(key, now=5))
    print("After expiry:", cache.get(key, now=11))
    cache.invalidate(key)
    print("Source reads:", source_reads, "(the dictionary is fake authoritative data)")


if __name__ == "__main__":
    main()
