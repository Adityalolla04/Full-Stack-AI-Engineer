"""Compare basic gradient updates and show L2 weight decay."""

import numpy as np


def optimize(method, target, steps=300, learning_rate=0.08):
    value = np.array([8.0, -6.0])
    velocity = np.zeros_like(value)
    first_moment = np.zeros_like(value)
    second_moment = np.zeros_like(value)
    beta_one, beta_two = 0.9, 0.999

    for step in range(1, steps + 1):
        gradient = value - target
        if method == "momentum":
            velocity = beta_one * velocity + (1.0 - beta_one) * gradient
            value -= learning_rate * velocity
        elif method == "adam":
            first_moment = beta_one * first_moment + (1.0 - beta_one) * gradient
            second_moment = beta_two * second_moment + (1.0 - beta_two) * gradient**2
            corrected_first = first_moment / (1.0 - beta_one**step)
            corrected_second = second_moment / (1.0 - beta_two**step)
            value -= learning_rate * corrected_first / (np.sqrt(corrected_second) + 1e-8)
        else:
            value -= learning_rate * gradient
    return value


def main():
    target = np.array([2.0, -1.0])
    for method in ("sgd", "momentum", "adam"):
        result = optimize(method, target)
        loss = np.sum((result - target) ** 2) / 2.0
        print(f"{method:9s} parameters={result.round(3)} loss={loss:.5f}")

    weights = np.array([3.0, -4.0])
    penalty_strength = 0.1
    print(
        f"L2 penalty for weights {weights}: "
        f"{penalty_strength * np.sum(weights**2) / 2:.2f}"
    )


if __name__ == "__main__":
    main()
