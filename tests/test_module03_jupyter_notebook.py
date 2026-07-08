import pytest
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

class TestPlotting:
    def test_simple_plot(self):
        x = np.linspace(0, 10, 100)
        y = np.sin(x)
        fig, ax = plt.subplots()
        ax.plot(x, y)
        assert len(ax.lines) == 1
        plt.close(fig)

    def test_plot_title(self):
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3], [1, 2, 3])
        ax.set_title('Test Plot')
        assert ax.get_title() == 'Test Plot'
        plt.close(fig)

class TestNumPy:
    def test_linspace(self):
        x = np.linspace(0, 10, 100)
        assert len(x) == 100
        assert x[0] == 0
        assert x[-1] == 10

    def test_sin_function(self):
        assert np.sin(0) == 0
        assert round(np.sin(np.pi / 2), 5) == 1

class TestPandas:
    def test_dataframe_creation(self):
        df = pd.DataFrame({'A': [1, 2, 3]})
        assert df.shape == (3, 1)
