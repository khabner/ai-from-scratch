import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def r2_score( y_true, y_pred):
    numerator = np.sum((y_true - y_pred) ** 2)
    denominator = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (numerator / denominator)

def mse( y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

def mae( y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))

def rmse( y_true, y_pred):
    return np.sqrt(mse(y_true, y_pred))

def mape( y_true, y_pred):
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100


def log_loss( y_true, y_pred):
    return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

def confusion_matrix(y_true, y_pred):
    unique_values = np.unique(y_true)
    matrix = pd.DataFrame(np.zeros((len(unique_values), len(unique_values))), index=unique_values, columns=unique_values)
    for i in range(len(y_true)):
        matrix.loc[y_true[i], y_pred[i]] += 1
    return matrix

def precision(y_true, y_pred, positive=1):
    matrix = confusion_matrix(y_true, y_pred)
    tp = matrix.loc[positive, positive]
    fp = matrix.loc[:, positive].sum() - tp
    return tp / (tp + fp)

def recall(y_true, y_pred, positive=1):
    matrix = confusion_matrix(y_true, y_pred)
    tp = matrix.loc[positive, positive]
    fn = matrix.loc[positive, :].sum() - tp
    return tp / (tp + fn)

def f1_score(y_true, y_pred, positive=1):
    p = precision(y_true, y_pred, positive)
    r = recall(y_true, y_pred, positive)
    return 2 * p * r / (p + r)

def accuracy(y_true, y_pred):
    matrix = confusion_matrix(y_true, y_pred)
    tp_tn = np.trace(matrix)
    return tp_tn / np.sum(matrix.values)

def visualize_confusion_matrix(y_true, y_pred):
    matrix = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(8, 6))
    plt.imshow(matrix, cmap='Blues')
    plt.colorbar()
    plt.xticks(np.arange(len(matrix.columns)), matrix.columns)
    plt.yticks(np.arange(len(matrix.index)), matrix.index)
    plt.xlabel('Predicted')
    plt.ylabel('True')
    plt.title('Confusion Matrix')
    for i in range(len(matrix.index)):
        for j in range(len(matrix.columns)):
            plt.text(j, i, matrix.iloc[i, j], ha='center', va='center', color='red')
    plt.show()
    

# y_true = np.array([1, 0, 1, 1, 0, 1, 1, 0, 1, 0])
# y_pred = np.array([1, 1, 1, 1, 0, 1, 0, 1, 0, 0])
# print(f'precision: {precision(y_true, y_pred)}')
# print(f'recall: {recall(y_true, y_pred)}')
# print(f'f1_score: {f1_score(y_true, y_pred)}')
# visualize_confusion_matrix(y_true, y_pred)

