"""Route synthetic requests across healthy API instances."""


def distribute(requests, backends):
    healthy = [backend for backend in backends if backend["healthy"]]
    counts = {backend["name"]: 0 for backend in healthy}
    if not healthy:
        return counts
    for index, _request in enumerate(requests):
        backend = healthy[index % len(healthy)]
        counts[backend["name"]] += 1
    return counts


def main():
    backends = [
        {"name": "api-a", "healthy": True},
        {"name": "api-b", "healthy": False},
        {"name": "api-c", "healthy": True},
    ]
    requests = [f"request-{number}" for number in range(7)]
    print("Round-robin assignments:", distribute(requests, backends))


if __name__ == "__main__":
    main()
