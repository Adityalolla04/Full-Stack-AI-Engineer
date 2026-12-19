"""Keep imputation, encoding, scaling, and model selection inside a pipeline."""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def main():
    rng = np.random.default_rng(3)
    size = 160
    data = pd.DataFrame(
        {
            "visits": rng.integers(0, 15, size).astype(float),
            "monthly_spend": rng.normal(80, 25, size).clip(5, 180),
            "plan": rng.choice(["basic", "plus", "pro"], size=size),
        }
    )
    labels = (
        (data["visits"] + (data["plan"] == "pro").astype(int) * 2) > 8
    ).astype(int)
    data.loc[[7, 29], "monthly_spend"] = np.nan

    train_x, test_x, train_y, test_y = train_test_split(
        data, labels, test_size=0.25, random_state=3, stratify=labels
    )
    numeric = Pipeline(
        [("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]
    )
    categorical = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    preprocess = ColumnTransformer(
        [
            ("numeric", numeric, ["visits", "monthly_spend"]),
            ("categorical", categorical, ["plan"]),
        ]
    )
    pipeline = Pipeline(
        [
            ("preprocess", preprocess),
            ("model", LogisticRegression(max_iter=1000)),
        ]
    )
    search = GridSearchCV(
        pipeline,
        {"model__C": [0.1, 1.0, 10.0]},
        cv=3,
        scoring="accuracy",
    )
    search.fit(train_x, train_y)
    print("Best regularization C:", search.best_params_["model__C"])
    print(f"Validation accuracy (CV): {search.best_score_:.3f}")
    print(f"Held-out test accuracy: {search.score(test_x, test_y):.3f}")


if __name__ == "__main__":
    main()
