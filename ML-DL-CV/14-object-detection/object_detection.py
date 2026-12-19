"""Calculate box IoU and apply score-ordered non-maximum suppression."""

import numpy as np


def intersection_over_union(first, second):
    left = max(first[0], second[0])
    top = max(first[1], second[1])
    right = min(first[2], second[2])
    bottom = min(first[3], second[3])
    intersection = max(0.0, right - left) * max(0.0, bottom - top)
    area_first = max(0.0, first[2] - first[0]) * max(0.0, first[3] - first[1])
    area_second = max(0.0, second[2] - second[0]) * max(0.0, second[3] - second[1])
    union = area_first + area_second - intersection
    return intersection / union if union else 0.0


def non_max_suppression(boxes, scores, threshold=0.5):
    remaining = list(np.argsort(scores)[::-1])
    kept = []
    while remaining:
        best = remaining.pop(0)
        kept.append(best)
        remaining = [
            index
            for index in remaining
            if intersection_over_union(boxes[best], boxes[index]) <= threshold
        ]
    return kept


def main():
    boxes = np.array(
        [[10, 10, 50, 50], [14, 12, 49, 48], [60, 10, 90, 40]], dtype=float
    )
    scores = np.array([0.93, 0.81, 0.74])
    print(f"IoU of first two boxes: {intersection_over_union(boxes[0], boxes[1]):.3f}")
    print("Indices kept after NMS:", non_max_suppression(boxes, scores))


if __name__ == "__main__":
    main()
