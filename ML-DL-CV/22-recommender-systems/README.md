# Recommender Systems

[ML-DL-CV overview](../README.md)

## In simple terms

A recommender estimates which items a user may find useful. Content-based systems use item or user attributes; collaborative filtering learns patterns from interactions such as ratings, clicks, or purchases.

## Core ideas

- Matrix factorization represents users and items with compact latent vectors.
- Hold out interactions when evaluating; do not train on the rating being tested.
- New users and items have no interaction history, creating a cold-start problem.

## Real-world example

A book service can rank unseen titles for each reader from past ratings. A production system also needs popularity or content-based fallbacks for new readers and books.

## Runnable Python example

Run [recommender_systems.py](recommender_systems.py) from the repository root:

```bash
python ML-DL-CV/22-recommender-systems/recommender_systems.py
```

The script trains a small matrix-factorization model with SGD and reports held-out rating error on a fixed toy interaction table.

## Check your understanding

Describe how the model learns user and item factors, how you would split interactions for a future-facing evaluation, and what you would recommend to a new user.
