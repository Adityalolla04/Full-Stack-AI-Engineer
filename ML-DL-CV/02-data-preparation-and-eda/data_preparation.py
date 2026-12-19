"""Inspect a tiny tabular dataset before modeling."""

import pandas as pd


def main():
    records = pd.DataFrame(
        {
            "customer_id": ["A", "B", "B", "C", "D"],
            "visits": [3, 5, 5, None, 2],
            "plan": ["basic", "pro", "pro", "basic", None],
            "renewed": [1, 1, 1, 0, 0],
        }
    )

    print("Rows and columns:", records.shape)
    print("\nMissing values:")
    print(records.isna().sum().to_string())
    print(f"\nDuplicate rows: {records.duplicated().sum()}")
    print(f"Unique customers: {records['customer_id'].nunique()}")
    print("\nPlan counts (including missing):")
    print(records["plan"].value_counts(dropna=False).to_string())

    cleaned = records.drop_duplicates().copy()
    cleaned["visits"] = cleaned["visits"].fillna(cleaned["visits"].median())
    cleaned["plan"] = cleaned["plan"].fillna("unknown")
    print("\nAfter duplicate removal and simple imputation:")
    print(cleaned.to_string(index=False))


if __name__ == "__main__":
    main()
