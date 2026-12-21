def lower_bound(sorted_values, target):
    left = 0
    right = len(sorted_values)
    while left < right:
        middle = (left + right) // 2
        if sorted_values[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left


def main():
    values = [1, 3, 4, 4, 8]
    print(f"First position with a value at least 4 in {values}: {lower_bound(values, 4)}")
    print(f"Insertion position for 6: {lower_bound(values, 6)}")


if __name__ == "__main__":
    main()
