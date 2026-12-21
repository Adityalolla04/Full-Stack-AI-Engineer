"""Demonstrate cache hits, expiry, and invalidation with a logical clock."""


class Cache:
    def __init__(self):
        self._entries = {}

    def get(self, key, now):
        entry = self._entries.get(key)
        if entry is None or now >= entry["expires_at"]:
            self._entries.pop(key, None)
            return None
        return entry["value"]

    def put(self, key, value, now, ttl):
        self._entries[key] = {"value": value, "expires_at": now + ttl}

    def invalidate(self, key):
        self._entries.pop(key, None)


def main():
    cache = Cache()
    cache.put("learner-7:topic-3", "summary-v1", now=10, ttl=5)
    print("At t=12:", cache.get("learner-7:topic-3", now=12))
    print("At t=20 after expiry:", cache.get("learner-7:topic-3", now=20))
    cache.put("learner-7:topic-3", "summary-v2", now=21, ttl=5)
    cache.invalidate("learner-7:topic-3")
    print("After invalidation:", cache.get("learner-7:topic-3", now=22))


if __name__ == "__main__":
    main()
