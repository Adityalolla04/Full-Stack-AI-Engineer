"""Protect a shared counter invariant while worker threads increment it."""

from threading import Lock, Thread


class SafeCounter:
    def __init__(self):
        self.value = 0
        self._lock = Lock()

    def increment(self):
        with self._lock:
            self.value += 1


def main():
    counter = SafeCounter()
    worker_count = 4
    increments_per_worker = 1_000

    def increment_many():
        for _ in range(increments_per_worker):
            counter.increment()

    workers = [Thread(target=increment_many) for _ in range(worker_count)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    print("Expected:", worker_count * increments_per_worker)
    print("Observed:", counter.value)


if __name__ == "__main__":
    main()
