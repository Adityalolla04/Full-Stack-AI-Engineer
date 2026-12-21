"""Compose an assistant from interchangeable retrieval collaborators."""


class KeywordRetriever:
    def retrieve(self, query):
        return [f"keyword match for {query}"]


class RecentRetriever:
    def retrieve(self, query):
        return [f"recent document related to {query}"]


class Assistant:
    def __init__(self, retriever):
        self.retriever = retriever

    def answer_context(self, query):
        return self.retriever.retrieve(query)


def main():
    for retriever in (KeywordRetriever(), RecentRetriever()):
        assistant = Assistant(retriever)
        print(assistant.answer_context("replication lag"))


if __name__ == "__main__":
    main()
