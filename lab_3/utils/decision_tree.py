import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple


class TreeNode:
    # leaves are nodes that have no children and have a label (value of the feature)
    # non-leaves are nodes that have children and a feature (one of the features in the dataset)
    def __init__(self, feature=None, is_leaf=False, label=None, class_probs={}):
        self.feature = feature  
        self.is_leaf = is_leaf  
        self.class_probs = class_probs
        self.label = label 
        self.children = {} 


class C45Tree:
    def __init__(self, max_depth=None, min_samples_split=1):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.root = None

    def fit(self, X, y, depth=0):
        """Build the tree and store it, so predict() works after a plain fit().

        The node is still returned, so the older `tree.root = tree.fit(...)`
        form keeps working too.
        """
        node = self._build(X, y, depth)
        if depth == 0:
            self.root = node
        return node

    def _build(self, X, y, depth=0):
        if len(np.unique(y)) == 1:
            return TreeNode(is_leaf=True, label=np.unique(y)[0], class_probs={y.iloc[0]: 1})
        if len(X.columns) == 0 or (self.max_depth and depth >= self.max_depth) or len(y) < self.min_samples_split:
            # return the most common class
            class_counts = np.bincount(y)
            class_probs = {cls: count / len(y) for cls, count in enumerate(class_counts)}

            return TreeNode(is_leaf=True, label=np.argmax(class_counts), class_probs=class_probs)
        
        # getting the best feature
        best_feature = self._best_feature_to_split(X, y)
        if not best_feature:
            return TreeNode(is_leaf=True, label=np.argmax(np.bincount(y)))

        node = TreeNode(feature=best_feature)

        # fill children's nodes
        for value in np.unique(X[best_feature]):
            subset_X = X[X[best_feature] == value].drop(columns=[best_feature])
            subset_y = y[X[best_feature] == value]
            node.children[value] = self._build(subset_X, subset_y, depth + 1)

        return node

    def _best_feature_to_split(self, X, y):
        best_gain_ratio = -1
        best_feature = None
        for feature in X.columns:
            gain_ratio = self._gain_ratio(X, y, feature)
            if gain_ratio > best_gain_ratio:
                best_gain_ratio = gain_ratio
                best_feature = feature
        return best_feature

    # C4.5 algorithm
    def _gain_ratio(self, X, y, feature):
        unique_values = X[feature]
        total_entropy = self._entropy(y)
        info_x = self._cond_entropy(unique_values, y)
        split_info = self._split_info(unique_values)

        gain_ratio = (total_entropy - info_x) / split_info if split_info != 0 else 0
        return gain_ratio

    def _entropy(self, y):
        _, counts = np.unique(y, return_counts=True)
        probabilities = counts / len(y)
        log_prob = np.log2(probabilities)
        log_prob[log_prob == -np.inf] = 0
        return -np.sum(probabilities * log_prob)

    def _cond_entropy(self, x, y):
        unique_x, counts = np.unique(x, return_counts=True)
        probabilities = counts / len(x)
        result = np.array(probabilities * np.array([self._entropy(y[x == x_]) for x_ in unique_x]))
        return np.sum(result)
    
    def _split_info(self, x):
        _, counts = np.unique(x, return_counts=True)
        probabilities = counts / len(x)
        log_prob = np.log2(probabilities)
        log_prob[log_prob == -np.inf] = 0
        return -np.sum(probabilities * log_prob)

    # returns the predicted class and the probabilities of each class

    def predict_one(self, x, node) -> Tuple[int, dict]:
        if node.is_leaf:
            return node.label, node.class_probs
        feature_value = x.get(node.feature)
        child_node = node.children.get(feature_value)
        if not child_node:
            return None, {0: 0.5, 1: 0.5}
        return self.predict_one(x, child_node)
    
    def predict_proba(self, X):
        return [self.predict_one(x, self.root)[1] for _, x in X.iterrows()]

    def predict(self, X):
        return [self.predict_one(x, self.root)[0] for _, x in X.iterrows()]


    def paint_tree(self, node, depth=0, ax=None, pos=(0.5, 1), parent_pos=None, text=None):
        if ax is None:
            _, ax = plt.subplots(figsize=(12, 8))
            ax.set_axis_off()
        
        if node.is_leaf:
            ax.text(pos[0], pos[1], f'Leaf: {node.label}', ha='center', va='center', bbox=dict(facecolor='lightgreen', edgecolor='black'))
        else:
            ax.text(pos[0], pos[1], f'Node: {node.feature}', ha='center', va='center', bbox=dict(facecolor='lightblue', edgecolor='black'))
        
        if parent_pos:
            ax.plot([parent_pos[0], pos[0]], [parent_pos[1], pos[1]], 'k-')
            if text:
                ax.text((parent_pos[0] + pos[0]) / 2, (parent_pos[1] + pos[1]) / 2, text, ha='center', va='center')
        
        if not node.is_leaf:
            num_children = len(node.children)
            for i, (value, child_node) in enumerate(node.children.items()):
                child_pos = (pos[0] - 0.5 + (i + 1) / (num_children + 1), pos[1] - 0.1)
                self.paint_tree(child_node, depth + 1, ax, child_pos, pos, text=value)
        
        if depth == 0:
            plt.show()

