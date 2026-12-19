"""Fit a diagonal Gaussian anomaly model and choose a validation threshold."""

import numpy as np


def log_probability(features, mean, variance):
    log_terms = -0.5 * (
        np.log(2.0 * np.pi * variance) + (features - mean) ** 2 / variance
    )
    return log_terms.sum(axis=1)


def main():
    rng = np.random.default_rng(21)
    normal_train = rng.normal(loc=0.0, scale=1.0, size=(400, 2))
    normal_validation = rng.normal(loc=0.0, scale=1.0, size=(100, 2))
    anomalies = rng.normal(loc=4.0, scale=0.6, size=(20, 2))
    validation = np.vstack([normal_validation, anomalies])
    labels = np.array([0] * len(normal_validation) + [1] * len(anomalies))

    mean = normal_train.mean(axis=0)
    variance = normal_train.var(axis=0).clip(min=1e-6)
    validation_log_probability = log_probability(validation, mean, variance)
    normal_scores = validation_log_probability[labels == 0]
    threshold = np.quantile(normal_scores, 0.05)
    predictions = (validation_log_probability < threshold).astype(int)

    true_positives = int(((predictions == 1) & (labels == 1)).sum())
    false_positives = int(((predictions == 1) & (labels == 0)).sum())
    print(f"Chosen log-probability threshold: {threshold:.2f}")
    print(f"Detected anomalies: {true_positives}/{int(labels.sum())}")
    print(f"Normal examples flagged: {false_positives}/{int((labels == 0).sum())}")
    print("Unusual observations are not automatically harmful or erroneous.")


if __name__ == "__main__":
    main()
