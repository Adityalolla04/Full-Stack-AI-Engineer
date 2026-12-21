"""Coordinate parsing, chunking, and indexing through one ingestion facade."""


class Parser:
    def parse(self, text):
        return text.split()


class Chunker:
    def chunk(self, words, size):
        return [" ".join(words[index:index + size]) for index in range(0, len(words), size)]


class InMemoryIndex:
    def __init__(self):
        self.documents = {}

    def store(self, document_id, chunks):
        self.documents[document_id] = chunks


class IngestionFacade:
    def __init__(self, parser, chunker, index):
        self.parser = parser
        self.chunker = chunker
        self.index = index

    def ingest(self, document_id, text):
        words = self.parser.parse(text)
        chunks = self.chunker.chunk(words, size=3)
        self.index.store(document_id, chunks)
        return len(chunks)


def main():
    index = InMemoryIndex()
    ingest = IngestionFacade(Parser(), Chunker(), index)
    print("Chunks stored:", ingest.ingest("doc-11", "small facades coordinate focused collaborators"))
    print("Index:", index.documents)


if __name__ == "__main__":
    main()
