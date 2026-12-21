"""Compare partition responses for a reservation and a view counter."""


def reserve_last_seat(has_quorum):
    if not has_quorum:
        return "defer reservation: global seat count is uncertain"
    return "reservation accepted"


def record_view(region, local_count, partitioned):
    return {
        "region": region,
        "local_count": local_count + 1,
        "reconcile_later": partitioned,
    }


def main():
    print("Enrollment:", reserve_last_seat(has_quorum=False))
    print("View counter:", record_view("west", 18, partitioned=True))


if __name__ == "__main__":
    main()
