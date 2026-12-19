"""Trace recurrent hidden states and attention with an explicit padding mask."""

import numpy as np


def softmax(values):
    shifted = values - np.max(values, axis=-1, keepdims=True)
    exponentials = np.exp(shifted)
    return exponentials / exponentials.sum(axis=-1, keepdims=True)


def main():
    tokens = np.array([[0.2, 0.1], [0.7, 0.3], [0.1, 0.8], [0.0, 0.0]])
    valid_tokens = np.array([True, True, True, False])
    input_weights = np.array([[0.5, -0.2], [0.3, 0.4]])
    recurrent_weights = np.array([[0.2, 0.1], [-0.3, 0.2]])
    hidden = np.zeros(2)
    states = []

    for token, valid in zip(tokens, valid_tokens):
        if valid:
            hidden = np.tanh(input_weights @ token + recurrent_weights @ hidden)
        states.append(hidden.copy())
    states = np.array(states)

    query = np.array([0.4, -0.1])
    scores = states @ query
    scores[~valid_tokens] = -np.inf
    attention = softmax(scores)
    context = attention @ states

    print("Recurrent hidden-state shape:", states.shape)
    print("Attention over valid tokens:", attention.round(3))
    print("Context vector:", context.round(3))
    print("Padding is masked so it receives zero attention.")


if __name__ == "__main__":
    main()
