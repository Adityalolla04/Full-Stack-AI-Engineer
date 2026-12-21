def combinations(values, size):
    results = []
    path = []

    def choose(start):
        if len(path) == size:
            results.append(path.copy())
            return
        remaining = size - len(path)
        last_start = len(values) - remaining
        for index in range(start, last_start + 1):
            path.append(values[index])
            choose(index + 1)
            path.pop()

    choose(0)
    return results


def main():
    values = [1, 2, 3]
    print(f"Choose two from {values}: {combinations(values, 2)}")


if __name__ == "__main__":
    main()
