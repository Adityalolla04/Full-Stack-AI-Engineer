"""Map a synthetic food-delivery workload to database access patterns."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.seed_data import CUSTOMER, DALLAS_CENTER, RESTAURANTS


DAILY_ACTIVE_USERS = 10_000
SEARCHES_PER_USER_PER_DAY = 5
PEAK_FACTOR = 10
ACTIVE_DRIVERS = 300
DRIVER_UPDATE_INTERVAL_SECONDS = 5
SECONDS_PER_DAY = 24 * 60 * 60


def main() -> None:
    searches_per_day = DAILY_ACTIVE_USERS * SEARCHES_PER_USER_PER_DAY
    average_searches_per_second = searches_per_day / SECONDS_PER_DAY
    peak_searches_per_second = average_searches_per_second * PEAK_FACTOR
    driver_updates_per_second = ACTIVE_DRIVERS / DRIVER_UPDATE_INTERVAL_SECONDS

    print("FOOD DELIVERY DATABASE CHOICE (synthetic Dallas example)")
    print(f"Customer: {CUSTOMER['name']} in {CUSTOMER['city']}")
    print(f"Search: {CUSTOMER['search_query']!r}")
    print(
        "Search center: "
        f"{DALLAS_CENTER['latitude']}, {DALLAS_CENTER['longitude']} "
        "(synthetic demo coordinate)"
    )
    print(f"Fictional restaurants in shared sample data: {len(RESTAURANTS)}")
    for restaurant in RESTAURANTS:
        print(f"  - {restaurant['name']}: {len(restaurant['dishes'])} sample dishes")

    print("\nACCESS PATTERN -> STARTING STORE")
    choices = [
        ("orders, order items, payments", "PostgreSQL", "constraints and atomic checkout"),
        ("restaurants with nested menu options", "PostgreSQL first; MongoDB if justified", "aggregate-shaped catalogue reads"),
        ("short-lived cart and cached search", "Redis", "fast expiring key/value access"),
        ("relevance-ranked nearby dish search", "PostgreSQL first; Elasticsearch if needed", "text ranking plus geo filtering"),
        ("latest driver position", "Redis GEO for the live view", "frequent replacement of current location"),
        ("long-lived order tracking history", "PostgreSQL first; Cassandra if justified", "append-heavy, query-first history"),
    ]
    for data_kind, store, reason in choices:
        print(f"  {data_kind}: {store} - {reason}")

    print("\nBACK-OF-ENVELOPE TRAFFIC (assumptions, not benchmark measurements)")
    print(
        f"Searches/day: {DAILY_ACTIVE_USERS:,} users x "
        f"{SEARCHES_PER_USER_PER_DAY} searches = {searches_per_day:,}"
    )
    print(
        f"Average search request rate: {searches_per_day:,} / "
        f"{SECONDS_PER_DAY:,} seconds/day = {average_searches_per_second:.2f}/s"
    )
    print(
        f"Planning peak at {PEAK_FACTOR}x average: "
        f"{peak_searches_per_second:.2f} search requests/s"
    )
    print(
        f"Driver location writes: {ACTIVE_DRIVERS} drivers / "
        f"{DRIVER_UPDATE_INTERVAL_SECONDS} seconds = {driver_updates_per_second:.0f}/s"
    )
    print(
        "Decision: PostgreSQL alone is a reasonable starting point until "
        "measured query, scale, or freshness requirements call for another store."
    )


if __name__ == "__main__":
    main()
