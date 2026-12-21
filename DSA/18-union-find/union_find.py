class UnionFind:
    def __init__(self, items):
        self.parent = {item: item for item in items}
        self.size = {item: 1 for item in items}
        self.components = len(self.parent)

    def find(self, item):
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, first, second):
        first_root = self.find(first)
        second_root = self.find(second)
        if first_root == second_root:
            return False
        if self.size[first_root] < self.size[second_root]:
            first_root, second_root = second_root, first_root
        self.parent[second_root] = first_root
        self.size[first_root] += self.size[second_root]
        self.components -= 1
        return True


def main():
    groups = UnionFind(["A", "B", "C", "D", "E"])
    groups.union("A", "B")
    groups.union("B", "C")
    groups.union("D", "E")
    print(f"A and C are connected: {groups.find('A') == groups.find('C')}")
    print(f"Remaining components: {groups.components}")


if __name__ == "__main__":
    main()
