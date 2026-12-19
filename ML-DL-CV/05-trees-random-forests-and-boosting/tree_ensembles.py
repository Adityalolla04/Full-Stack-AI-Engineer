"""Compare a decision tree with bagging and boosting on toy data."""

from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def main():
    features, labels = make_classification(
        n_samples=300,
        n_features=6,
        n_informative=4,
        n_redundant=0,
        class_sep=0.8,
        random_state=9,
    )
    train_x, test_x, train_y, test_y = train_test_split(
        features, labels, test_size=0.25, random_state=9, stratify=labels
    )
    models = {
        "Single tree": DecisionTreeClassifier(max_depth=3, random_state=9),
        "Random forest": RandomForestClassifier(
            n_estimators=60, max_depth=4, random_state=9
        ),
        "Gradient boosting": GradientBoostingClassifier(
            n_estimators=40, max_depth=2, learning_rate=0.08, random_state=9
        ),
    }

    for name, model in models.items():
        model.fit(train_x, train_y)
        score = accuracy_score(test_y, model.predict(test_x))
        print(f"{name:18s} test accuracy: {score:.3f}")

    print("A feature-importance score is predictive, not causal evidence.")


if __name__ == "__main__":
    main()
