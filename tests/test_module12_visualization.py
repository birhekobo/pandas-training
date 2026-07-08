import pytest
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

class TestLinePlot:
    def test_line_plot_creation(self):
        df = pd.DataFrame({'Month': ['Jan', 'Feb', 'Mar'], 'Sales': [100, 200, 150]})
        fig, ax = plt.subplots()
        ax.plot(df['Month'], df['Sales'])
        assert len(ax.lines) == 1
        plt.close(fig)

    def test_multiple_lines(self):
        df = pd.DataFrame({
            'Month': ['Jan', 'Feb', 'Mar'],
            'A': [100, 200, 150],
            'B': [90, 180, 140]
        })
        fig, ax = plt.subplots()
        ax.plot(df['Month'], df['A'])
        ax.plot(df['Month'], df['B'])
        assert len(ax.lines) == 2
        plt.close(fig)

class TestScatterPlot:
    def test_scatter_plot_creation(self):
        df = pd.DataFrame({'X': [1, 2, 3, 4, 5], 'Y': [2, 4, 6, 8, 10]})
        fig, ax = plt.subplots()
        ax.scatter(df['X'], df['Y'])
        assert len(ax.collections) == 1
        plt.close(fig)

class TestHistogram:
    def test_histogram_creation(self):
        data = pd.Series([1, 2, 2, 3, 3, 3, 4, 4, 5])
        fig, ax = plt.subplots()
        ax.hist(data, bins=5)
        assert len(ax.patches) == 5
        plt.close(fig)

class TestBarPlot:
    def test_bar_plot_creation(self):
        df = pd.DataFrame({'Category': ['A', 'B', 'C'], 'Value': [10, 20, 15]})
        fig, ax = plt.subplots()
        ax.bar(df['Category'], df['Value'])
        assert len(ax.patches) == 3
        plt.close(fig)

    def test_grouped_bar_plot(self):
        df = pd.DataFrame({
            'Group': ['A', 'B'],
            'Q1': [10, 20],
            'Q2': [15, 25]
        })
        fig, ax = plt.subplots()
        x = np.arange(len(df))
        ax.bar(x - 0.2, df['Q1'], 0.4)
        ax.bar(x + 0.2, df['Q2'], 0.4)
        assert len(ax.patches) == 4
        plt.close(fig)

class TestBoxPlot:
    def test_box_plot_creation(self):
        data = [pd.Series([1, 2, 3, 4, 5]), pd.Series([2, 3, 4, 5, 6])]
        fig, ax = plt.subplots()
        ax.boxplot(data, tick_labels=['A', 'B'])
        assert len(ax.lines) > 0
        plt.close(fig)

class TestPieChart:
    def test_pie_chart_creation(self):
        df = pd.DataFrame({'Category': ['A', 'B', 'C'], 'Revenue': [100, 200, 150]})
        fig, ax = plt.subplots()
        ax.pie(df['Revenue'], labels=df['Category'])
        assert len(ax.patches) == 3
        plt.close(fig)

class TestAreaPlot:
    def test_area_plot_creation(self):
        df = pd.DataFrame({'Month': ['Jan', 'Feb', 'Mar'], 'A': [10, 20, 15], 'B': [5, 10, 8]})
        fig, ax = plt.subplots()
        ax.stackplot(df['Month'], df['A'], df['B'])
        assert len(ax.collections) >= 1
        plt.close(fig)
