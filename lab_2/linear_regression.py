import numpy as np

class MatrixLinearRegression:
    def __init__(self):
        self.bias = None
        self.weights = None
        
    def fit(self, X, y):
        X = np.insert(X, 0, 1, axis=1) #add vector one
        XT_X_inv = np.linalg.inv(X.T @ X) # (X.T * X)^-1
        weights = np.linalg.multi_dot([XT_X_inv, X.T, y])
        self.bias, self.weights = weights[0], weights[1:]

    def predict(self, X_test):
        return X_test @ self.weights + self.bias
