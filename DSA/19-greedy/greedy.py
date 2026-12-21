def select_non_overlapping(intervals):
    selected = []
    finish_time = None
    for start, finish in sorted(intervals, key=lambda interval: interval[1]):
        if finish_time is None or start >= finish_time:
            selected.append((start, finish))
            finish_time = finish
    return selected


def main():
    meetings = [(1, 3), (2, 4), (3, 5), (0, 7), (5, 7)]
    print(f"Maximum compatible meeting schedule: {select_non_overlapping(meetings)}")


if __name__ == "__main__":
    main()
