"""Check access before delegating a document read."""


class DocumentReader:
    def __init__(self, documents):
        self.documents = documents

    def read(self, document_id):
        return self.documents[document_id]


class AccessCheckingProxy:
    def __init__(self, reader, permissions):
        self.reader = reader
        self.permissions = permissions

    def read(self, user, document_id):
        if user not in self.permissions.get(document_id, set()):
            raise PermissionError("document access denied")
        return self.reader.read(document_id)


def main():
    proxy = AccessCheckingProxy(
        DocumentReader({"doc-2": "synthetic course notes"}),
        {"doc-2": {"learner-1"}},
    )
    print(proxy.read("learner-1", "doc-2"))
    try:
        proxy.read("learner-2", "doc-2")
    except PermissionError as error:
        print(error)


if __name__ == "__main__":
    main()
