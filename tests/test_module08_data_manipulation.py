import pytest
import pandas as pd
import numpy as np

class TestApply:
    def test_apply_on_column(self):
        df = pd.DataFrame({'A': [1, 2, 3]})
        result = df['A'].apply(lambda x: x * 2)
        assert result.tolist() == [2, 4, 6]

    def test_apply_on_rows(self):
        df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        result = df.apply(lambda row: row['A'] + row['B'], axis=1)
        assert result.tolist() == [4, 6]

class TestMap:
    def test_map_series(self):
        s = pd.Series(['a', 'b', 'c'])
        mapping = {'a': 1, 'b': 2, 'c': 3}
        result = s.map(mapping)
        assert result.tolist() == [1, 2, 3]

    def test_map_with_function(self):
        s = pd.Series([1, 2, 3])
        result = s.map(lambda x: x ** 2)
        assert result.tolist() == [1, 4, 9]

class TestTransform:
    def test_transform_group(self):
        df = pd.DataFrame({'Group': ['A', 'A', 'B', 'B'], 'Value': [1, 2, 3, 4]})
        result = df.groupby('Group')['Value'].transform('sum')
        assert result.tolist() == [3, 3, 7, 7]

class TestFiltering:
    def test_loc_filtering(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4], 'B': [10, 20, 30, 40]})
        result = df.loc[df['A'] > 2, ['A', 'B']]
        assert result.shape == (2, 2)

    def test_query_filtering(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4], 'B': [10, 20, 30, 40]})
        result = df.query('A > 2 and B < 40')
        assert len(result) == 1

class TestSorting:
    def test_sort_values(self):
        df = pd.DataFrame({'A': [3, 1, 2], 'B': [30, 10, 20]})
        result = df.sort_values('A')
        assert result['A'].tolist() == [1, 2, 3]

    def test_sort_multi(self):
        df = pd.DataFrame({'A': [1, 1, 2], 'B': [3, 1, 2]})
        result = df.sort_values(['A', 'B'], ascending=[True, False])
        assert result['B'].tolist() == [3, 1, 2]

class TestRanking:
    def test_rank(self):
        s = pd.Series([1, 2, 2, 3])
        result = s.rank(method='dense')
        assert result.tolist() == [1.0, 2.0, 2.0, 3.0]

    def test_rank_min(self):
        s = pd.Series([1, 2, 2, 3])
        result = s.rank(method='min')
        assert result.tolist() == [1.0, 2.0, 2.0, 4.0]
