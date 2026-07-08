import pytest
import pandas as pd
import numpy as np

class TestMissingValues:
    def test_dropna(self):
        df = pd.DataFrame({'A': [1, None, 3, None], 'B': [4, 5, None, 7]})
        assert df.dropna().shape == (1, 2)

    def test_fillna(self):
        df = pd.DataFrame({'A': [1, None, 3]})
        result = df.fillna(0)
        assert result.iloc[1, 0] == 0

    def test_fillna_ffill(self):
        df = pd.DataFrame({'A': [1, None, None, 4]})
        result = df.ffill()
        assert result.iloc[2, 0] == 1

class TestDuplicates:
    def test_drop_duplicates(self):
        df = pd.DataFrame({'A': [1, 2, 2, 3, 3, 3], 'B': [4, 5, 5, 6, 6, 6]})
        assert df.drop_duplicates().shape == (3, 2)

class TestTypeConversion:
    def test_to_numeric(self):
        s = pd.Series(['1', '2', '3.5'])
        result = pd.to_numeric(s)
        assert result.dtype == 'float64'

    def test_astype(self):
        df = pd.DataFrame({'A': [1.0, 2.0, 3.0]})
        result = df.astype({'A': 'int32'})
        assert result.dtypes['A'] == 'int32'

class TestOutliers:
    def test_iqr_method(self):
        df = pd.DataFrame({'A': [1, 2, 3, 4, 5, 100]})
        Q1 = df['A'].quantile(0.25)
        Q3 = df['A'].quantile(0.75)
        IQR = Q3 - Q1
        result = df[(df['A'] >= Q1 - 1.5 * IQR) & (df['A'] <= Q3 + 1.5 * IQR)]
        assert len(result) == 5
