class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def reverse(head):
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


def values_from(head):
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def main():
    first = Node("A")
    first.next = Node("B")
    first.next.next = Node("C")
    reversed_head = reverse(first)
    print(f"Reversed linked-list values: {values_from(reversed_head)}")


if __name__ == "__main__":
    main()
