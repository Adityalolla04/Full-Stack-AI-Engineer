"""Illustrate face embeddings, pose keypoints, and pinhole-camera geometry."""

import numpy as np


def cosine_similarity(first, second):
    denominator = np.linalg.norm(first) * np.linalg.norm(second)
    return float(first @ second / denominator) if denominator else 0.0


def project_point(point_3d, focal_length, principal_point):
    x, y, depth = point_3d
    if depth <= 0:
        raise ValueError("A projected point must be in front of the camera.")
    return np.array(
        [
            focal_length * x / depth + principal_point[0],
            focal_length * y / depth + principal_point[1],
        ]
    )


def main():
    face_embedding_a = np.array([0.2, 0.8, 0.1, 0.5])
    face_embedding_b = np.array([0.18, 0.77, 0.12, 0.48])
    print(
        "Cosine similarity between example face descriptors:",
        round(cosine_similarity(face_embedding_a, face_embedding_b), 3),
    )

    pose_keypoints = {
        "left_shoulder": (0.35, 0.42),
        "right_shoulder": (0.65, 0.42),
        "left_hip": (0.40, 0.72),
        "right_hip": (0.60, 0.72),
    }
    print("Pose keypoints (normalized image coordinates):", pose_keypoints)

    pixel = project_point((1.0, 0.5, 5.0), focal_length=800.0, principal_point=(320, 240))
    recovered_x = (pixel[0] - 320) * 5.0 / 800.0
    print("Projected pixel:", pixel.round(1))
    print(f"Recovered horizontal coordinate at known depth: {recovered_x:.2f}")
    print("These calculations illustrate geometry; they are not trained CV models.")


if __name__ == "__main__":
    main()
