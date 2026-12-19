"""Save, reload, and time a reproducible preprocessing-and-model pipeline."""

import tempfile
import time
from pathlib import Path

import joblib
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main():
    features, labels = make_classification(
        n_samples=240,
        n_features=5,
        n_informative=3,
        n_redundant=0,
        random_state=20,
    )
    train_x, test_x, train_y, test_y = train_test_split(
        features, labels, test_size=0.25, random_state=20, stratify=labels
    )
    pipeline = make_pipeline(StandardScaler(), LogisticRegression(random_state=20))
    pipeline.fit(train_x, train_y)

    with tempfile.TemporaryDirectory() as temporary_directory:
        artifact = Path(temporary_directory) / "classifier.joblib"
        joblib.dump(pipeline, artifact)
        loaded_model = joblib.load(artifact)
        start = time.perf_counter()
        predictions = loaded_model.predict(test_x)
        elapsed = time.perf_counter() - start

    accuracy = (predictions == test_y).mean()
    print(f"Reloaded pipeline accuracy: {accuracy:.3f}")
    print(f"Batch inference latency: {elapsed * 1000:.2f} ms")
    print("Artifact and preprocessing were saved together, then cleaned up.")
    print("Feature drift is a monitoring signal; it does not alone prove model failure.")


if __name__ == "__main__":
    main()
