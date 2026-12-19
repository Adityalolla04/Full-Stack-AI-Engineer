"""Compare scaled SVM/KNN baselines with a Naive Bayes classifier."""

from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


def main():
    features, labels = make_classification(
        n_samples=240,
        n_features=5,
        n_informative=3,
        n_redundant=0,
        class_sep=0.9,
        random_state=21,
    )
    train_x, test_x, train_y, test_y = train_test_split(
        features, labels, test_size=0.25, random_state=21, stratify=labels
    )
    models = {
        "RBF SVM": make_pipeline(StandardScaler(), SVC()),
        "5-nearest neighbors": make_pipeline(
            StandardScaler(), KNeighborsClassifier(n_neighbors=5)
        ),
        "Gaussian Naive Bayes": GaussianNB(),
    }

    for name, model in models.items():
        model.fit(train_x, train_y)
        score = accuracy_score(test_y, model.predict(test_x))
        print(f"{name:22s} test accuracy: {score:.3f}")
    print("Scaling matters especially for distance- and margin-based methods.")


if __name__ == "__main__":
    main()
