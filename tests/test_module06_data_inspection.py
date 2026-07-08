import pytest
import pandas as pd
import numpy as np

class TestBasicInspection:
    def test_shape(self):
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        assert df.shape == (3, 2)

    def test_columns(self):
        df = pd.DataFrame({'A': [1], 'B': [2], 'C': [3]})
        assert list(df.columns) == ['A', 'B', 'C']

    def test_dtypes(self):
        df = pd.DataFrame({'int': [1], 'float': [1.5], 'str': ['a']})
        assert df['int'].dtype == 'int64'
        assert df['float'].dtype == 'float64'

class TestHeadTail:
    def test_head(self):
        df = pd.DataFrame({'A': range(10)})
        assert len(df.head()) == 5
        assert len(df.head(3)) == 3

    def test_tail(self):
        df = pd.DataFrame({'A': range(10)})
        assert len(df.tail()) == 5
        assert df.tail(1)['A'].iloc[0] == 9

class TestSummaryStats:
    def test_describe(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4, 5]})
        desc = df.describe()
        assert desc.loc['mean', 'A'] == 3.0
        assert desc.loc['min', 'A'] == 1.0
        assert desc.loc['max', 'A'] == 5.0

    def test_info(self):
        df = pd.DataFrame({'A': [1, 2, 3]})
        assert df.memory_usage().sum() > 0

class TestValueCounts:
    def test_value_counts(self):
        s = pd.Series(['a', 'b', 'a', 'c', 'b', 'b'])
        counts = s.value_counts()
        assert counts['b'] == 3
        assert counts['a'] == 2

    def test_nunique(self):
        s = pd.Series([1, 2, 2, 3, 3, 3])
        assert s.nunique() == 3

class TestMissingValues:
    def test_isnull_sum(self):
        df = pd.DataFrame({'A': [1, None, 3, None]})
        assert df.isnull().sum()['A'] == 2

    def test_isnull_mean(self):
        df = pd.DataFrame({'A': [1, None, 3, None]})
        assert df.isnull().mean()['A'] == 0.5
