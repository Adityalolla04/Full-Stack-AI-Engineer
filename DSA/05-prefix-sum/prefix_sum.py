def build_prefix_sums(values):
    prefixes = [0]
    for value in values:
        prefixes.append(prefixes[-1] + value)
    return prefixes


def range_sum(prefixes, left, right):
    return prefixes[right + 1] - prefixes[left]


def main():
    values = [3, 2, 7, 1]
    prefixes = build_prefix_sums(values)
    print(f"Values: {values}; sum from index 1 through 3: {range_sum(prefixes, 1, 3)}")


if __name__ == "__main__":
    main()
