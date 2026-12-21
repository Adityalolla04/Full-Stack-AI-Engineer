class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for character in word:
            node = node.children.setdefault(character, TrieNode())
        node.is_word = True

    def contains(self, word):
        node = self._find_node(word)
        return node is not None and node.is_word

    def has_prefix(self, prefix):
        return self._find_node(prefix) is not None

    def _find_node(self, text):
        node = self.root
        for character in text:
            node = node.children.get(character)
            if node is None:
                return None
        return node


def main():
    words = Trie()
    for word in ("train", "trace", "tree"):
        words.insert(word)
    print(f"Prefix 'tr' exists: {words.has_prefix('tr')}")
    print(f"'tr' is a complete stored word: {words.contains('tr')}")
    print(f"'trace' is a complete stored word: {words.contains('trace')}")


if __name__ == "__main__":
    main()
