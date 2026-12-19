"""Inspect permutation importance and recall across synthetic cohorts."""

import numpy as np
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main():
    rng = np.random.default_rng(19)
    sample_count = 240
    cohort = rng.integers(0, 2, sample_count)
    signal = rng.normal(size=sample_count) + 0.25 * cohort
    noise = rng.normal(size=sample_count)
    labels = (signal + rng.normal(0, 0.7, sample_count) > 0).astype(int)
    features = np.column_stack([signal, noise])
    train_x, test_x, train_y, test_y, train_group, test_group = train_test_split(
        features,
        labels,
        cohort,
        test_size=0.3,
        random_state=19,
        stratify=labels,
    )
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(train_x, train_y)
    importance = permutation_importance(
        model, test_x, test_y, n_repeats=8, random_state=19
    )

    for name, value in zip(("signal", "noise"), importance.importances_mean):
        print(f"Permutation importance for {name}: {value:.3f}")
    predictions = model.predict(test_x)
    for group in np.unique(test_group):
        selected = test_group == group
        recall = recall_score(test_y[selected], predictions[selected], zero_division=0)
        print(f"Cohort {group} recall: {recall:.3f} ({selected.sum()} examples)")
    print("Importance is not causality; small subgroup samples make rates uncertain.")


if __name__ == "__main__":
    main()
