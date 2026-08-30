import numpy as np

class KNN:
    def __init__(self, k=3, regression=False):
        self.k = k
        self.regression = regression

    def fit(self, X_train, y_train):
        self.X_train = X_train
        self.y_train = y_train

    def predict(self, X):
        y_pred = [self._predict(x) for x in X]
        return np.array(y_pred)

    def _euclidean_distances(self, x):
        return np.sqrt(np.sum((self.X_train - x) ** 2, axis=1))

    def most_common(self, arr):
        labels = np.unique(arr)
        counts = np.zeros(len(labels))
        for i, label in enumerate(labels):
            counts[i] = np.sum(arr == label)
        return labels[np.argmax(counts)]

    def _predict(self, x):
        # Compute distances between x and all examples in the training set
        distances = self._euclidean_distances(x)
        # Sort by distance and return indices of the first k neighbors
        k_indices = np.argsort(distances)[:self.k]
        # Extract the labels of the k nearest neighbor training samples
        k_nearest_labels = self.y_train[k_indices]

        # return np.mean(k_nearest_labels) if self.regression else np.bincount(k_nearest_labels).argmax()
        return self.most_common(k_nearest_labels) if not self.regression else np.mean(k_nearest_labels)