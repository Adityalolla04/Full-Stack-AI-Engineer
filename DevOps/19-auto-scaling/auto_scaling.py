"""Apply a bounded scaling rule to fake utilization measurements."""


def desired_capacity(utilization, current, minimum=1, maximum=5, target=70):
    if utilization > target and current < maximum:
        return current + 1
    if utilization < target / 2 and current > minimum:
        return current - 1
    return max(minimum, min(maximum, current))


def main():
    current = 2
    for utilization in (35, 92, 48):
        current = desired_capacity(utilization, current)
        print(f"Fake utilization {utilization}% -> desired capacity {current}")
    print("Only an integer was simulated; no resources were changed.")


if __name__ == "__main__":
    main()
