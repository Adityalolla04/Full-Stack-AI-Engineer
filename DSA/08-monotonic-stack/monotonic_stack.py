def next_greater_values(values):
    answers = [-1] * len(values)
    unresolved = []

    for index, value in enumerate(values):
        while unresolved and values[unresolved[-1]] < value:
            previous_index = unresolved.pop()
            answers[previous_index] = value
        unresolved.append(index)
    return answers


def main():
    values = [2, 1, 4, 3]
    print(f"Next greater values to the right of {values}: {next_greater_values(values)}")


if __name__ == "__main__":
    main()
