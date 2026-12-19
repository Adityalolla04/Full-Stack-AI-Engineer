"""Train a small tanh network on XOR using explicit backpropagation."""

import numpy as np


def sigmoid(values):
    return 1.0 / (1.0 + np.exp(-np.clip(values, -30.0, 30.0)))


def main():
    features = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    labels = np.array([[0], [1], [1], [0]], dtype=float)
    rng = np.random.default_rng(5)
    input_to_hidden = rng.normal(0, 0.5, (2, 4))
    hidden_bias = np.zeros((1, 4))
    hidden_to_output = rng.normal(0, 0.5, (4, 1))
    output_bias = np.zeros((1, 1))
    rate = 0.8

    for _ in range(6000):
        hidden_values = np.tanh(features @ input_to_hidden + hidden_bias)
        probabilities = sigmoid(hidden_values @ hidden_to_output + output_bias)
        output_error = probabilities - labels
        output_gradient = hidden_values.T @ output_error / len(features)
        output_bias_gradient = output_error.mean(axis=0, keepdims=True)
        hidden_error = (output_error @ hidden_to_output.T) * (1.0 - hidden_values**2)
        hidden_gradient = features.T @ hidden_error / len(features)
        hidden_bias_gradient = hidden_error.mean(axis=0, keepdims=True)

        hidden_to_output -= rate * output_gradient
        output_bias -= rate * output_bias_gradient
        input_to_hidden -= rate * hidden_gradient
        hidden_bias -= rate * hidden_bias_gradient

    hidden_values = np.tanh(features @ input_to_hidden + hidden_bias)
    probabilities = sigmoid(hidden_values @ hidden_to_output + output_bias).ravel()
    print("XOR probabilities:", probabilities.round(3))
    print("XOR predictions:  ", (probabilities >= 0.5).astype(int))
    print("Expected labels:  ", labels.ravel().astype(int))


if __name__ == "__main__":
    main()
