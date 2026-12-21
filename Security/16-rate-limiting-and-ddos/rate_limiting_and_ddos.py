"""Apply a deterministic in-memory sliding-window request limit."""

from collections import deque


class SlidingWindowLimiter:
    def __init__(self, limit, window_seconds):
        self.limit = limit
        self.window_seconds = window_seconds
        self.events = deque()
        self.last_seen = None

    def allow_at(self, now):
        if self.last_seen is not None and now < self.last_seen:
            return False
        self.last_seen = now
        while self.events and now - self.events[0] >= self.window_seconds:
            self.events.popleft()
        if len(self.events) >= self.limit:
            return False
        self.events.append(now)
        return True


limiter = SlidingWindowLimiter(limit=3, window_seconds=10)
assert [limiter.allow_at(t) for t in (0, 1, 2)] == [True, True, True]
assert not limiter.allow_at(3)
assert limiter.allow_at(10)
print("Synthetic event sequence is limited locally; no requests are sent.")
