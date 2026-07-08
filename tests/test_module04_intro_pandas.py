import pytest
import pandas as pd
import numpy as np

class TestSeriesCreation:
    def test_series_from_list(self):
        s = pd.Series([1, 2, 3, 4, 5])
        assert isinstance(s, pd.Series)
        assert len(s) == 5
        assert s.dtype == 'int64'

    def test_series_from_dict(self):
        s = pd.Series({'a': 1, 'b': 2, 'c': 3})
        assert s['a'] == 1
        assert s.index.tolist() == ['a', 'b', 'c']

class TestDataFrameCreation:
    def test_dataframe_from_dict(self):
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        assert df.shape == (3, 2)
        assert df.columns.tolist() == ['A', 'B']

    def test_dataframe_column_access(self):
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        assert df['A'].tolist() == [1, 2, 3]
        assert df.A.tolist() == [1, 2, 3]

class TestDataSelection:
    def test_loc_selection(self):
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]}, index=['a', 'b', 'c'])
        assert df.loc['a', 'A'] == 1
        assert df.loc[['a', 'b']].shape == (2, 2)

    def test_iloc_selection(self):
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        assert df.iloc[0, 0] == 1
        assert df.iloc[:, 0].tolist() == [1, 2, 3]

class TestFiltering:
    def test_boolean_filtering(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4, 5], 'B': [10, 20, 30, 40, 50]})
        result = df[df['A'] > 3]
        assert len(result) == 2
        assert result['A'].tolist() == [4, 5]

    def test_multiple_conditions(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4, 5], 'B': [10, 20, 30, 40, 50]})
        result = df[(df['A'] > 2) & (df['B'] < 40)]
        assert len(result) == 1
