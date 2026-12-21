"""Simulate a token bucket with a deterministic clock and one fake caller."""


class TokenBucket:
    def __init__(self, capacity, refill_per_second, now=0.0):
        self.capacity = capacity
        self.refill_per_second = refill_per_second
        self.tokens = float(capacity)
        self.last_checked = now

    def allow(self, now):
        elapsed = max(0.0, now - self.last_checked)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_per_second)
        self.last_checked = now
        if self.tokens < 1:
            return False
        self.tokens -= 1
        return True


def main():
    bucket = TokenBucket(capacity=3, refill_per_second=0.5)
    for moment in (0, 0, 0, 0, 2, 4):
        print(f"at t={moment:>2}: allowed={bucket.allow(moment)}, remaining={bucket.tokens:.1f}")
    print("A production limiter needs shared coordination across application instances.")


if __name__ == "__main__":
    main()
