"""Show how a lagging read replica affects read-after-write behavior."""


class ReplicatedNotes:
    def __init__(self):
        self.primary = {}
        self.follower = {}

    def save(self, note_id, text):
        self.primary[note_id] = text

    def replicate(self):
        self.follower = self.primary.copy()

    def read(self, note_id, prefer_fresh=False):
        source = self.primary if prefer_fresh else self.follower
        return source.get(note_id)


def main():
    notes = ReplicatedNotes()
    notes.primary["note-1"] = "original text"
    notes.replicate()
    notes.save("note-1", "edited text")
    print("Follower read:", notes.read("note-1"))
    print("Read-after-write:", notes.read("note-1", prefer_fresh=True))
    notes.replicate()
    print("Follower after replication:", notes.read("note-1"))


if __name__ == "__main__":
    main()
