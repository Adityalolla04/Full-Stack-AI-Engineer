from collections import deque


def brackets_are_balanced(text):
    matching_open = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in matching_open:
            if not stack or stack.pop() != matching_open[character]:
                return False
    return not stack


def main():
    jobs = deque(["prepare", "review", "publish"])
    print(f"Balanced brackets in '([])': {brackets_are_balanced('([])')}")
    print(f"Next job in arrival order: {jobs.popleft()}")


if __name__ == "__main__":
    main()
