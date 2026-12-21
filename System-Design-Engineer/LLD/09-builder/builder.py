"""Build a validated immutable configuration from related options."""

from dataclasses import dataclass


@dataclass(frozen=True)
class IngestionConfig:
    source: str
    chunk_size: int
    overlap: int


class IngestionConfigBuilder:
    def __init__(self, source):
        self.source = source
        self.chunk_size = 500
        self.overlap = 50

    def with_chunking(self, chunk_size, overlap):
        self.chunk_size = chunk_size
        self.overlap = overlap
        return self

    def build(self):
        if not self.source:
            raise ValueError("source is required")
        if self.chunk_size <= 0 or not 0 <= self.overlap < self.chunk_size:
            raise ValueError("overlap must be nonnegative and smaller than chunk size")
        return IngestionConfig(self.source, self.chunk_size, self.overlap)


def main():
    config = IngestionConfigBuilder("upload-17.pdf").with_chunking(400, 40).build()
    print(config)


if __name__ == "__main__":
    main()
