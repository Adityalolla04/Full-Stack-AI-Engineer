def merge_sort(values):
    source = list(values)
    target = [0] * len(source)
    width = 1

    while width < len(source):
        for start in range(0, len(source), width * 2):
            middle = min(start + width, len(source))
            end = min(start + width * 2, len(source))
            left = start
            right = middle

            for output in range(start, end):
                if left < middle and (right >= end or source[left] <= source[right]):
                    target[output] = source[left]
                    left += 1
                else:
                    target[output] = source[right]
                    right += 1
        source, target = target, source
        width *= 2
    return source


def main():
    values = [8, 3, 7, 4, 9, 2]
    print(f"Merge-sorted values: {merge_sort(values)}")


if __name__ == "__main__":
    main()
