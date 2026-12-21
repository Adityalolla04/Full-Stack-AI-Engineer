"""Demonstrate a token bucket with synthetic request times."""


class TokenBucket:
    def __init__(self, capacity, refill_per_second):
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self.tokens = capacity
        self.updated_at = 0.0

    def allow(self, now, cost=1):
        elapsed = max(0.0, now - self.updated_at)
        self.tokens = min(
            self.capacity, self.tokens + elapsed * self.refill_per_second
        )
        self.updated_at = max(self.updated_at, now)
        if self.tokens < cost:
            return False
        self.tokens -= cost
        return True


def main():
    bucket = TokenBucket(capacity=3, refill_per_second=0.5)
    for now in (0, 0, 0, 0, 2, 4):
        print(f"t={now:>2}: {'allowed' if bucket.allow(now) else 'limited'}")


if __name__ == "__main__":
    main()
