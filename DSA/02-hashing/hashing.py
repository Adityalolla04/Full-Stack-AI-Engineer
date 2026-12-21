def two_sum(values, target):
    seen_indices = {}
    for index, value in enumerate(values):
        complement = target - value
        if complement in seen_indices:
            return seen_indices[complement], index
        seen_indices[value] = index
    return None


def main():
    values = [4, 9, 2, 11]
    result = two_sum(values, 13)
    print(f"Values: {values}; target: 13; matching indices: {result}")


if __name__ == "__main__":
    main()
