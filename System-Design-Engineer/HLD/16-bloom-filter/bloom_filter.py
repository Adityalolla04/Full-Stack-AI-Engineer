"""Use a Bloom filter to skip exact lookups for definitely absent keys."""

import hashlib


class BloomFilter:
    def __init__(self, size, hash_count):
        self.size = size
        self.hash_count = hash_count
        self.bits = [False] * size

    def _positions(self, value):
        digest = hashlib.sha256(value.encode("utf-8")).digest()
        for index in range(self.hash_count):
            start = index * 4
            number = int.from_bytes(digest[start:start + 4], "big")
            yield number % self.size

    def add(self, value):
        for position in self._positions(value):
            self.bits[position] = True

    def might_contain(self, value):
        return all(self.bits[position] for position in self._positions(value))


def main():
    filter_ = BloomFilter(size=256, hash_count=4)
    for digest in ("hash-a", "hash-b", "hash-c"):
        filter_.add(digest)
    for digest in ("hash-a", "hash-z"):
        print(f"{digest}: maybe present={filter_.might_contain(digest)}")
    print("A positive still requires an exact database lookup.")


if __name__ == "__main__":
    main()
