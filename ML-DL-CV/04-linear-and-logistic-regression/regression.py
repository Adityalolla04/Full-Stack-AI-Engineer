"""Fit simple linear and logistic regression models with NumPy."""

import numpy as np


def sigmoid(values):
    values = np.clip(values, -30.0, 30.0)
    return 1.0 / (1.0 + np.exp(-values))


def fit_linear(features, target, learning_rate=0.05, steps=1500):
    weights = np.zeros(features.shape[1])
    bias = 0.0
    for _ in range(steps):
        error = features @ weights + bias - target
        weights -= learning_rate * (2.0 / len(target)) * features.T @ error
        bias -= learning_rate * 2.0 * error.mean()
    return weights, bias


def fit_logistic(features, labels, learning_rate=0.2, steps=2000):
    weights = np.zeros(features.shape[1])
    bias = 0.0
    for _ in range(steps):
        probabilities = sigmoid(features @ weights + bias)
        error = probabilities - labels
        weights -= learning_rate * (features.T @ error) / len(labels)
        bias -= learning_rate * error.mean()
    return weights, bias


def main():
    hours = np.array([[1.0], [2.0], [3.0], [4.0], [5.0]])
    minutes = np.array([18.0, 25.0, 33.0, 39.0, 47.0])
    weights, bias = fit_linear(hours, minutes)
    estimate = float(np.array([6.0]) @ weights + bias)
    print(f"Linear model estimate for 6 hours: {estimate:.1f} minutes")

    study_hours = np.array([[0.5], [1.0], [1.5], [2.0], [2.5], [3.0]])
    completed = np.array([0, 0, 0, 1, 1, 1], dtype=float)
    weights, bias = fit_logistic(study_hours, completed)
    probabilities = sigmoid(study_hours @ weights + bias)
    print("Logistic completion probabilities:", probabilities.round(2))
    print("The 0.5 classification threshold is a choice, not a law.")


if __name__ == "__main__":
    main()
