"""Simulate round-robin routing among healthy fake backends."""


class LocalBalancer:
    def __init__(self, backends):
        self.backends = backends
        self.cursor = 0

    def choose(self):
        healthy = [name for name, is_healthy in self.backends if is_healthy]
        if not healthy:
            return None
        selected = healthy[self.cursor % len(healthy)]
        self.cursor += 1
        return selected


def main():
    balancer = LocalBalancer([("app-a", True), ("app-b", False), ("app-c", True)])
    print("Simulated choices:", [balancer.choose() for _ in range(5)])
    print("The example does not open a port or contact a backend.")


if __name__ == "__main__":
    main()
