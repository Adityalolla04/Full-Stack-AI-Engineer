"""Estimate synthetic storage and peak upload throughput."""


def estimate_storage(users, files_per_user_per_month, megabytes_per_file, months):
    return users * files_per_user_per_month * megabytes_per_file * months


def main():
    annual_gb = estimate_storage(
        users=10_000,
        files_per_user_per_month=2,
        megabytes_per_file=5,
        months=12,
    ) / 1_000
    burst_uploads = 1_000
    burst_seconds = 10 * 60
    uploads_per_second = burst_uploads / burst_seconds
    print(f"Annual raw storage: {annual_gb:.0f} GB")
    print(f"Ten-minute burst rate: {uploads_per_second:.2f} uploads/s")
    print("Add indexes, versions, and replication separately.")


if __name__ == "__main__":
    main()
