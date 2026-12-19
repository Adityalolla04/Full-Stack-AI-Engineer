"""Cluster a small dataset and inspect its lower-dimensional representation."""

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def main():
    rng = np.random.default_rng(7)
    centers = np.array([[1.0, 10.0, 2.0], [8.0, 80.0, 4.0], [4.0, 40.0, 9.0]])
    features = np.vstack(
        [center + rng.normal(0.0, [0.5, 5.0, 0.4], size=(30, 3)) for center in centers]
    )
    scaled = StandardScaler().fit_transform(features)

    clusters = KMeans(n_clusters=3, n_init=10, random_state=7).fit_predict(scaled)
    pca = PCA(n_components=2).fit(scaled)
    print("Cluster counts:", np.bincount(clusters))
    print("Explained variance in two PCA components:", pca.explained_variance_ratio_.round(3))
    print("PCA coordinates for first three rows:")
    print(pca.transform(scaled[:3]).round(2))
    print("Cluster IDs are arbitrary labels, not discovered ground-truth classes.")


if __name__ == "__main__":
    main()
