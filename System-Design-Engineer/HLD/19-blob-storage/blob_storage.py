"""Keep synthetic document bytes separate from their metadata records."""


class DocumentStore:
    def __init__(self):
        self.objects = {}
        self.metadata = {}

    def upload(self, document_id, owner, content):
        object_key = f"private/{document_id}"
        self.objects[object_key] = content
        self.metadata[document_id] = {"owner": owner, "object_key": object_key}

    def download(self, document_id, requester):
        record = self.metadata[document_id]
        if record["owner"] != requester:
            raise PermissionError("document access denied")
        return self.objects[record["object_key"]]


def main():
    store = DocumentStore()
    store.upload("doc-5", "learner-4", b"synthetic pdf bytes")
    print("Owner download:", store.download("doc-5", "learner-4"))
    try:
        store.download("doc-5", "learner-9")
    except PermissionError as error:
        print("Other learner:", error)


if __name__ == "__main__":
    main()
