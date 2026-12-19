"""Show why records from one entity must stay in the same data split."""

import numpy as np
from sklearn.model_selection import GroupShuffleSplit, train_test_split


def main():
    rng = np.random.default_rng(12)
    customers = np.repeat(np.arange(20), 3)
    customer_signal = rng.normal(size=20)
    features = np.column_stack(
        [np.repeat(customer_signal, 3), rng.normal(size=len(customers))]
    )
    labels = (features[:, 0] > 0).astype(int)

    random_train, random_test = train_test_split(
        np.arange(len(labels)), test_size=0.25, random_state=4, stratify=labels
    )
    group_split = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=4)
    group_train, group_test = next(
        group_split.split(features, labels, groups=customers)
    )

    random_overlap = set(customers[random_train]) & set(customers[random_test])
    group_overlap = set(customers[group_train]) & set(customers[group_test])
    assert not group_overlap

    print(f"Random split: {len(random_overlap)} customers appear on both sides.")
    print(f"Grouped split: {len(group_overlap)} customers appear on both sides.")
    print(
        "Grouped rows (train/test): "
        f"{len(group_train)} / {len(group_test)}"
    )
    print("Use a time-ordered split instead when the goal is future forecasting.")


if __name__ == "__main__":
    main()
