"""Small numerical checks for common ML math and statistics."""

import numpy as np


def main():
    features = np.array([[1.0, 2.0], [2.0, 1.0], [3.0, 4.0]])
    weights = np.array([0.5, -0.25])
    target = np.array([0.8, 0.7, 0.9])

    predictions = features @ weights
    residuals = predictions - target
    mean_squared_error = np.mean(residuals**2)
    gradient = (2.0 / len(target)) * features.T @ residuals

    values = np.array([2.0, 4.0, 4.0, 10.0])
    print(f"Feature matrix shape: {features.shape}")
    print(f"Predictions: {predictions.round(3)}")
    print(f"Mean squared error: {mean_squared_error:.4f}")
    print(f"Gradient with respect to weights: {gradient.round(4)}")
    print(f"Mean / population variance: {values.mean():.2f} / {values.var():.2f}")


if __name__ == "__main__":
    main()
