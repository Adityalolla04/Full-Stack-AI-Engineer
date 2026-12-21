"""Demonstrate a process-local singleton for immutable application settings."""

from threading import Lock


class Settings:
    _instance = None
    _lock = Lock()

    def __new__(cls, region):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance.region = region
        return cls._instance


def main():
    first = Settings("west")
    second = Settings("east")
    print("Same process-local object:", first is second)
    print("Configured region remains:", second.region)


if __name__ == "__main__":
    main()
