"""Compose a cache decorator around a retrieval component."""


class MemoryRetriever:
    def __init__(self):
        self.calls = 0

    def retrieve(self, query):
        self.calls += 1
        return [f"document about {query}"]


class CachingRetriever:
    def __init__(self, wrapped):
        self.wrapped = wrapped
        self.cache = {}

    def retrieve(self, query):
        if query not in self.cache:
            self.cache[query] = self.wrapped.retrieve(query)
        return self.cache[query]


def main():
    source = MemoryRetriever()
    retriever = CachingRetriever(source)
    print(retriever.retrieve("caching"))
    print(retriever.retrieve("caching"))
    print("Underlying searches:", source.calls)


if __name__ == "__main__":
    main()
