def maximum_window_sum(values, width):
    if width <= 0 or width > len(values):
        raise ValueError("width must be between 1 and the input length")

    window_sum = sum(values[:width])
    best_sum = window_sum
    for right in range(width, len(values)):
        window_sum += values[right] - values[right - width]
        best_sum = max(best_sum, window_sum)
    return best_sum


def main():
    values = [2, 5, 1, 7, 3]
    print(f"Largest sum of three consecutive values in {values}: {maximum_window_sum(values, 3)}")


if __name__ == "__main__":
    main()
