import pandas as pd
import matplotlib.pyplot as plt

class StatisticsVisualization:
    @staticmethod
    def _visualize_stat(stat, title: str):
        stat.plot(kind='bar')
        plt.title(title)
        plt.show()

    @staticmethod
    def visualize_count(data: pd.DataFrame):
        StatisticsVisualization._visualize_stat(data.count(), 'Count')

    @staticmethod
    def visualize_mean(data: pd.DataFrame):
        StatisticsVisualization._visualize_stat(data.mean(), 'Mean')

    @staticmethod
    def visualize_std(data: pd.DataFrame):
        StatisticsVisualization._visualize_stat(data.std(), 'Standard Deviation')

    @staticmethod
    def visualize_min(data: pd.DataFrame):
        StatisticsVisualization._visualize_stat(data.min(), 'Minimum')

    @staticmethod
    def visualize_max(data: pd.DataFrame):
        StatisticsVisualization._visualize_stat(data.max(), 'Maximum')

    @staticmethod
    def visualize_quantile(data: pd.DataFrame, q: float):
        StatisticsVisualization._visualize_stat(data.quantile(q), f'{q * 100}th Quantile')
    
    @staticmethod
    def visualize_quantiles(data: pd.DataFrame):
        quantiles = [0.25, 0.5, 0.75]
        fig, axes = plt.subplots(1, 3, figsize=(16, 5))
        fig.suptitle('Quantiles', fontsize=16)

        for i, q in enumerate(quantiles):
            data.quantile(q).plot(kind='bar', ax=axes[i], title=f'{q * 100}th Quantile')

        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust layout to fit titles
        plt.show()

    @staticmethod
    def visualize_corr(data: pd.DataFrame):
        corr = data.corr()
        plt.matshow(corr)
        plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
        plt.yticks(range(len(corr.columns)), corr.columns)
        plt.colorbar()
        plt.show()

    @staticmethod
    def visualize_all(data: pd.DataFrame):
        fig, axes = plt.subplots(3, 2, figsize=(22, 17))
        fig.suptitle('Summary Statistics', fontsize=16)

        data.count().plot(kind='bar', ax=axes[0, 0], title='Count')
        data.mean().plot(kind='bar', ax=axes[0, 1], title='Mean')
        data.std().plot(kind='bar', ax=axes[1, 0], title='Standard Deviation')
        data.min().plot(kind='bar', ax=axes[1, 1], title='Minimum')
        data.max().plot(kind='bar', ax=axes[2, 0], title='Maximum')
    

        fig.delaxes(axes[2, 1])  # Remove unused subplot
        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust layout to fit titles

        plt.show()

    @staticmethod
    def visualize_3d(data: pd.DataFrame):
        fig = plt.figure(figsize=(10, 7))
        ax = fig.add_subplot(111, projection='3d')

        ax.scatter(data.iloc[:, 0], data.iloc[:, 1], data.iloc[:, 2], c='skyblue', s=60)
        ax.view_init(30, 185)

        ax.set_xlabel(data.columns[0])
        ax.set_ylabel(data.columns[1])
        ax.set_zlabel(data.columns[2])

        plt.show()