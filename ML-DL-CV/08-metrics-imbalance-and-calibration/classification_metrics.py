"""Inspect threshold metrics and probability calibration on toy predictions."""

import numpy as np
from sklearn.metrics import brier_score_loss, confusion_matrix, precision_score, recall_score


def main():
    labels = np.array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0])
    probabilities = np.array([0.72, 0.63, 0.41, 0.35, 0.22, 0.58, 0.18, 0.12, 0.08, 0.04])

    print(f"Positive prevalence: {labels.mean():.2f}")
    print(f"Brier score (lower is better): {brier_score_loss(labels, probabilities):.3f}")
    for threshold in (0.5, 0.3):
        predictions = (probabilities >= threshold).astype(int)
        matrix = confusion_matrix(labels, predictions, labels=[0, 1])
        precision = precision_score(labels, predictions, zero_division=0)
        recall = recall_score(labels, predictions, zero_division=0)
        print(
            f"\nThreshold {threshold:.1f}: precision={precision:.2f}, "
            f"recall={recall:.2f}\nConfusion matrix [ [TN, FP], [FN, TP] ]:\n{matrix}"
        )
    print("\nA threshold should reflect the relative costs of false positives and negatives.")


if __name__ == "__main__":
    main()
