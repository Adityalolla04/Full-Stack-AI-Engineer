"""Simulate closed, open, and half-open dependency-breaker states."""


class CircuitBreaker:
    def __init__(self, failure_threshold):
        self.failure_threshold = failure_threshold
        self.failures = 0
        self.state = "closed"

    def call(self, succeeds):
        if self.state == "open":
            self.state = "half-open"
        if self.state == "half-open" and not succeeds:
            self.state = "open"
            self.failures = self.failure_threshold
            return "rejected; probe failed"
        if not succeeds:
            self.failures += 1
            if self.failures >= self.failure_threshold:
                self.state = "open"
            return "dependency failed"
        self.failures = 0
        self.state = "closed"
        return "response returned"


def main():
    breaker = CircuitBreaker(failure_threshold=2)
    for succeeds in (False, False, True, True):
        result = breaker.call(succeeds)
        print(f"{breaker.state}: {result}")


if __name__ == "__main__":
    main()
