"""Fit a small matrix-factorization recommender with SGD."""

import numpy as np


def rmse(ratings, global_mean, user_factors, item_factors, rows):
    errors = [
        ratings[user, item]
        - global_mean
        - user_factors[user] @ item_factors[item]
        for user, item in rows
    ]
    return float(np.sqrt(np.mean(np.square(errors))))


def main():
    rng = np.random.default_rng(22)
    true_users = rng.normal(0.0, 0.7, size=(8, 3))
    true_items = rng.normal(0.0, 0.7, size=(7, 3))
    ratings = np.clip(np.round(3.2 + true_users @ true_items.T, 1), 1.0, 5.0)
    observed = np.argwhere(np.ones_like(ratings, dtype=bool))
    order = rng.permutation(len(observed))
    training = observed[order[:40]]
    testing = observed[order[40:]]
    global_mean = ratings[training[:, 0], training[:, 1]].mean()
    user_factors = rng.normal(0, 0.1, (ratings.shape[0], 3))
    item_factors = rng.normal(0, 0.1, (ratings.shape[1], 3))
    learning_rate, regularization = 0.015, 0.03

    for _ in range(2500):
        rng.shuffle(training)
        for user, item in training:
            error = (
                ratings[user, item]
                - global_mean
                - user_factors[user] @ item_factors[item]
            )
            old_user = user_factors[user].copy()
            old_item = item_factors[item].copy()
            user_factors[user] += learning_rate * (
                error * old_item - regularization * old_user
            )
            item_factors[item] += learning_rate * (
                error * old_user - regularization * old_item
            )

    print(
        "Held-out rating RMSE: "
        f"{rmse(ratings, global_mean, user_factors, item_factors, testing):.3f}"
    )
    user_index = 0
    scores = global_mean + user_factors[user_index] @ item_factors.T
    rated_items = training[training[:, 0] == user_index, 1]
    scores[rated_items] = -np.inf
    print(f"Top unseen item for user {user_index}: item {int(np.argmax(scores))}")
    print("New users or items need a fallback because they have no learned factors.")


if __name__ == "__main__":
    main()
