import pytest
import pandas as pd
import numpy as np

class TestMultiIndex:
    def test_create_multiindex(self):
        arrays = [['A', 'A', 'B', 'B'], [1, 2, 1, 2]]
        mi = pd.MultiIndex.from_arrays(arrays, names=['Group', 'Sub'])
        df = pd.DataFrame({'Value': [10, 20, 30, 40]}, index=mi)
        assert df.shape == (4, 1)

    def test_xs(self):
        arrays = [['A', 'A', 'B', 'B'], [1, 2, 1, 2]]
        mi = pd.MultiIndex.from_arrays(arrays, names=['Group', 'Sub'])
        df = pd.DataFrame({'Value': [10, 20, 30, 40]}, index=mi)
        result = df.xs('A', level='Group')
        assert result.shape == (2, 1)

    def test_swaplevel(self):
        arrays = [['A', 'A', 'B', 'B'], [1, 2, 1, 2]]
        mi = pd.MultiIndex.from_arrays(arrays, names=['Group', 'Sub'])
        df = pd.DataFrame({'Value': [10, 20, 30, 40]}, index=mi)
        swapped = df.swaplevel()
        assert list(swapped.index.names) == ['Sub', 'Group']

    def test_groupby_level(self):
        arrays = [['A', 'A', 'B', 'B'], [1, 2, 1, 2]]
        mi = pd.MultiIndex.from_arrays(arrays, names=['Group', 'Sub'])
        df = pd.DataFrame({'Value': [10, 20, 30, 40]}, index=mi)
        result = df.groupby(level='Group')['Value'].sum()
        assert result['A'] == 30
        assert result['B'] == 70

class TestWindowFunctions:
    def test_expanding(self):
        s = pd.Series([1, 2, 3, 4, 5])
        result = s.expanding().sum()
        assert result.iloc[0] == 1
        assert result.iloc[4] == 15

    def test_ewm(self):
        s = pd.Series([1, 2, 3, 4, 5])
        result = s.ewm(span=3, adjust=False).mean()
        assert len(result) == 5
        assert result.iloc[0] == 1.0

    def test_rank_methods(self):
        s = pd.Series([1, 2, 2, 3])
        dense = s.rank(method='dense')
        min_r = s.rank(method='min')
        max_r = s.rank(method='max')
        assert dense.tolist() == [1.0, 2.0, 2.0, 3.0]
        assert min_r.tolist() == [1.0, 2.0, 2.0, 4.0]
        assert max_r.tolist() == [1.0, 3.0, 3.0, 4.0]

class TestCategorical:
    def test_categorical_dtype(self):
        s = pd.Series(['a', 'b', 'c', 'a']).astype('category')
        assert s.dtype == 'category'

    def test_categorical_memory(self):
        n = 1000
        s_str = pd.Series(np.random.choice(['x', 'y', 'z'], n))
        s_cat = s_str.astype('category')
        assert s_cat.memory_usage(deep=True) < s_str.memory_usage(deep=True)

class TestPerformance:
    def test_cut(self):
        s = pd.Series(range(10))
        result = pd.cut(s, bins=3)
        assert len(result) == 10
        assert result.nunique() == 3

    def test_qcut(self):
        s = pd.Series(range(10))
        result = pd.qcut(s, q=4)
        assert len(result) == 10
        assert result.nunique() == 4

    def test_factorize(self):
        s = pd.Series(['a', 'b', 'c', 'a', 'b'])
        codes, uniques = pd.factorize(s)
        assert list(codes) == [0, 1, 2, 0, 1]
        assert list(uniques) == ['a', 'b', 'c']
