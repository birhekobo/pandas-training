import pytest
import pandas as pd
import numpy as np

class TestImports:
    def test_pandas_imported(self):
        assert pd is not None

    def test_numpy_imported(self):
        assert np is not None

    def test_pandas_version(self):
        assert hasattr(pd, '__version__')

class TestBasicSeries:
    def test_create_series_from_list(self):
        s = pd.Series([10, 20, 30, 40, 50])
        assert isinstance(s, pd.Series)
        assert len(s) == 5

    def test_series_name(self):
        s = pd.Series([1, 2, 3], name='test')
        assert s.name == 'test'

class TestBasicArray:
    def test_numpy_array_creation(self):
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.dtype in ('int32', 'int64')
        assert arr.shape == (5,)

    def test_array_conversion(self):
        data = [1, 2, 3]
        arr = np.array(data)
        assert list(arr) == data
