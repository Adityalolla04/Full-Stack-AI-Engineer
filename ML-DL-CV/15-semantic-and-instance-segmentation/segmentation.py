"""Compute semantic and instance mask overlap metrics on tiny arrays."""

import numpy as np


def intersection_over_union(predicted, actual):
    intersection = np.logical_and(predicted, actual).sum()
    union = np.logical_or(predicted, actual).sum()
    return float(intersection / union) if union else 1.0


def dice_score(predicted, actual):
    intersection = np.logical_and(predicted, actual).sum()
    total = predicted.sum() + actual.sum()
    return float(2 * intersection / total) if total else 1.0


def main():
    true_semantic = np.array(
        [[0, 1, 1, 0], [0, 1, 1, 0], [2, 2, 0, 0], [2, 2, 0, 0]]
    )
    predicted_semantic = np.array(
        [[0, 1, 1, 0], [0, 1, 0, 0], [2, 2, 0, 0], [2, 0, 0, 0]]
    )
    for class_id in (1, 2):
        predicted_mask = predicted_semantic == class_id
        actual_mask = true_semantic == class_id
        print(
            f"Class {class_id}: IoU={intersection_over_union(predicted_mask, actual_mask):.2f}, "
            f"Dice={dice_score(predicted_mask, actual_mask):.2f}"
        )

    true_instances = np.array([[0, 1, 1, 0], [0, 1, 2, 2], [0, 0, 2, 2]])
    predicted_instances = np.array([[0, 1, 1, 0], [0, 2, 2, 2], [0, 0, 2, 2]])
    for instance_id in (1, 2):
        predicted_mask = predicted_instances == instance_id
        actual_mask = true_instances == instance_id
        print(
            f"Instance {instance_id}: "
            f"IoU={intersection_over_union(predicted_mask, actual_mask):.2f}"
        )
    print("Semantic masks identify classes; instance masks also separate objects.")


if __name__ == "__main__":
    main()
