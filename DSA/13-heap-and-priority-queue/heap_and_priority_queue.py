import heapq


def main():
    tasks = [(3, 0, "write report"), (1, 1, "fix outage"), (1, 2, "reply to team")]
    heapq.heapify(tasks)

    next_task = heapq.heappop(tasks)
    print(f"Next task by priority and arrival order: {next_task[2]}")
    print(f"Remaining tasks: {[task[2] for task in sorted(tasks)]}")


if __name__ == "__main__":
    main()
