"""Estimate application replicas for a synthetic request load."""

from math import ceil


def replicas_needed(requests_per_second, capacity_per_replica, target_utilization):
    usable_capacity = capacity_per_replica * target_utilization
    return ceil(requests_per_second / usable_capacity)


def main():
    capacity = 120
    target_utilization = 0.7
    for load in (180, 620):
        replicas = replicas_needed(load, capacity, target_utilization)
        print(
            f"{load} requests/s needs {replicas} replicas "
            f"at {target_utilization:.0%} target utilization"
        )


if __name__ == "__main__":
    main()
