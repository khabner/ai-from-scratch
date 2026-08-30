import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def confusion_matrix(y_true, y_pred):
    unique_values = np.unique(y_true)
    matrix = pd.DataFrame(np.zeros((len(unique_values), len(unique_values))), index=unique_values, columns=unique_values)
    for i in range(len(y_true)):
        matrix.loc[y_true[i], y_pred[i]] += 1
    return matrix

def confusion_matrix_proba(y_true, y_pred_prob, threshold=0.5):
    y_pred = (y_pred_prob >= threshold).astype(int)
    return confusion_matrix(y_true, y_pred)

def precision(confusion_matrix, positive=1):
    tp = confusion_matrix.loc[positive, positive]
    fp = confusion_matrix.loc[:, positive].sum() - tp
    return tp / (tp + fp)

def recall(confusion_matrix, positive=1):
    tp = confusion_matrix.loc[positive, positive]
    fn = confusion_matrix.loc[positive, :].sum() - tp
    return tp / (tp + fn)

def f1_score(confusion_matrix, positive=1):
    p = precision(confusion_matrix, positive)
    r = recall(confusion_matrix, positive)
    return 2 * p * r / (p + r)

def accuracy(confusion_matrix):
    tp_tn = np.trace(confusion_matrix)
    return tp_tn / np.sum(confusion_matrix.values)

def false_positive_rate(confusion_matrix, positive=1):
    tn = np.sum(np.diag(confusion_matrix)) - confusion_matrix.loc[positive, positive]
    fp = confusion_matrix.loc[:, positive].sum() - confusion_matrix.loc[positive, positive]
    return fp / (fp + tn)

def auc(tpr, fpr):
    return np.trapz(tpr, fpr)


def visualize_confusion_matrix(confusion_matrix):
    plt.figure(figsize=(8, 6))
    plt.imshow(confusion_matrix, cmap='Blues')
    plt.colorbar()
    plt.xticks(np.arange(len(confusion_matrix.columns)), confusion_matrix.columns)
    plt.yticks(np.arange(len(confusion_matrix.index)), confusion_matrix.index)
    plt.xlabel('Predicted')
    plt.ylabel('True')
    plt.title('Confusion Matrix')
    for i in range(len(confusion_matrix.index)):
        for j in range(len(confusion_matrix.columns)):
            plt.text(j, i, confusion_matrix.iloc[i, j], ha='center', va='center', color='red')
    plt.show()
    

