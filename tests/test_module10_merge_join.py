import pytest
import pandas as pd
import numpy as np

class TestMerge:
    def test_inner_merge(self):
        left = pd.DataFrame({'key': [1, 2, 3], 'A': ['x', 'y', 'z']})
        right = pd.DataFrame({'key': [2, 3, 4], 'B': ['p', 'q', 'r']})
        result = pd.merge(left, right, on='key', how='inner')
        assert result.shape == (2, 3)
        assert result['A'].tolist() == ['y', 'z']

    def test_left_merge(self):
        left = pd.DataFrame({'key': [1, 2, 3], 'A': ['x', 'y', 'z']})
        right = pd.DataFrame({'key': [2, 3, 4], 'B': ['p', 'q', 'r']})
        result = pd.merge(left, right, on='key', how='left')
        assert result.shape == (3, 3)
        assert pd.isna(result.loc[0, 'B'])

    def test_right_merge(self):
        left = pd.DataFrame({'key': [1, 2, 3], 'A': ['x', 'y', 'z']})
        right = pd.DataFrame({'key': [2, 3, 4], 'B': ['p', 'q', 'r']})
        result = pd.merge(left, right, on='key', how='right')
        assert result.shape == (3, 3)
        assert pd.isna(result.loc[2, 'A'])

    def test_outer_merge(self):
        left = pd.DataFrame({'key': [1, 2, 3], 'A': ['x', 'y', 'z']})
        right = pd.DataFrame({'key': [2, 3, 4], 'B': ['p', 'q', 'r']})
        result = pd.merge(left, right, on='key', how='outer')
        assert result.shape == (4, 3)

class TestJoin:
    def test_inner_join_on_index(self):
        left = pd.DataFrame({'A': [1, 2, 3]}, index=['a', 'b', 'c'])
        right = pd.DataFrame({'B': [4, 5, 6]}, index=['b', 'c', 'd'])
        result = left.join(right, how='inner')
        assert result.shape == (2, 2)
        assert result.index.tolist() == ['b', 'c']

    def test_outer_join_on_index(self):
        left = pd.DataFrame({'A': [1, 2, 3]}, index=['a', 'b', 'c'])
        right = pd.DataFrame({'B': [4, 5, 6]}, index=['b', 'c', 'd'])
        result = left.join(right, how='outer')
        assert result.shape == (4, 2)

class TestConcat:
    def test_concat_rows(self):
        df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
        result = pd.concat([df1, df2], axis=0, ignore_index=True)
        assert result.shape == (4, 2)
        assert result.iloc[2, 0] == 5

    def test_concat_columns(self):
        df1 = pd.DataFrame({'A': [1, 2]})
        df2 = pd.DataFrame({'B': [3, 4]})
        result = pd.concat([df1, df2], axis=1)
        assert result.shape == (2, 2)

    def test_concat_with_different_columns(self):
        df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        df2 = pd.DataFrame({'C': [5, 6], 'D': [7, 8]})
        result = pd.concat([df1, df2], axis=0, join='outer')
        assert result.shape == (4, 4)
