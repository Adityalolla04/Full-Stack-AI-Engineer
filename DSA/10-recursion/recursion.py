def sum_to(number):
    if number <= 0:
        return 0
    return number + sum_to(number - 1)


def main():
    number = 4
    print(f"Sum from 1 through {number}: {sum_to(number)}")


if __name__ == "__main__":
    main()
