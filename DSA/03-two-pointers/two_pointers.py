def pair_with_sum(sorted_values, target):
    left = 0
    right = len(sorted_values) - 1

    while left < right:
        total = sorted_values[left] + sorted_values[right]
        if total == target:
            return sorted_values[left], sorted_values[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def main():
    values = [1, 3, 6, 8]
    print(f"Pair adding to 9 in {values}: {pair_with_sum(values, 9)}")


if __name__ == "__main__":
    main()
