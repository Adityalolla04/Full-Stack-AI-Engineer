"""Rank documents with interchangeable scoring strategies."""


class KeywordRanking:
    def score(self, query, document):
        title = document["title"].lower()
        return sum(word in title for word in query.lower().split())


class RecencyRanking:
    def score(self, query, document):
        return document["days_old"] * -1


def rank(query, documents, strategy):
    return sorted(documents, key=lambda document: strategy.score(query, document), reverse=True)


def main():
    documents = [
        {"title": "Cache design", "days_old": 3},
        {"title": "Replica consistency", "days_old": 1},
    ]
    for strategy in (KeywordRanking(), RecencyRanking()):
        print([doc["title"] for doc in rank("cache", documents, strategy)])


if __name__ == "__main__":
    main()
