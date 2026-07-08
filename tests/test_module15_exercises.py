import pytest
import pandas as pd
import numpy as np

class TestDataWrangling:
    def test_handle_missing_values(self):
        df = pd.DataFrame({'A': [1, None, 3, None], 'B': [4, 5, None, 7]})
        df_clean = df.dropna()
        assert len(df_clean) == 1
        df_filled = df.fillna(0)
        assert df_filled.isnull().sum().sum() == 0

    def test_remove_duplicates(self):
        df = pd.DataFrame({'A': [1, 2, 2, 3], 'B': [4, 5, 5, 6]})
        result = df.drop_duplicates()
        assert len(result) == 3

class TestAggregation:
    def test_groupby_multi_agg(self):
        df = pd.DataFrame({'G': ['A', 'A', 'B', 'B'], 'V': [1, 2, 3, 4]})
        result = df.groupby('G')['V'].agg(['sum', 'mean'])
        assert result.loc['A', 'sum'] == 3
        assert result.loc['B', 'mean'] == 3.5

    def test_pivot_table(self):
        df = pd.DataFrame({
            'Region': ['A', 'A', 'B', 'B'],
            'Cat': ['X', 'Y', 'X', 'Y'],
            'Val': [10, 20, 30, 40]
        })
        pivot = pd.pivot_table(df, index='Region', columns='Cat', values='Val')
        assert pivot.loc['A', 'X'] == 10
        assert pivot.loc['B', 'Y'] == 40

class TestMerging:
    def test_left_merge(self):
        left = pd.DataFrame({'key': [1, 2, 3], 'A': ['x', 'y', 'z']})
        right = pd.DataFrame({'key': [2, 3, 4], 'B': ['p', 'q', 'r']})
        result = pd.merge(left, right, on='key', how='left')
        assert result.shape == (3, 3)

    def test_merge_variance(self):
        actual = pd.DataFrame({'region': ['A', 'B'], 'revenue': [100, 200]})
        target = pd.DataFrame({'region': ['A', 'B'], 'target': [110, 180]})
        merged = pd.merge(actual, target, on='region')
        merged['variance'] = merged['revenue'] - merged['target']
        assert merged.loc[merged['variance'].idxmax(), 'region'] == 'B'

class TestTimeSeries:
    def test_resample(self):
        dates = pd.date_range('2024-01-01', periods=31, freq='D')
        df = pd.DataFrame({'V': range(31)}, index=dates)
        monthly = df.resample('ME').sum()
        assert len(monthly) == 1

    def test_rolling(self):
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = s.rolling(3).mean()
        assert pd.isna(result.iloc[0])
        assert result.iloc[2] == 2.0

    def test_anomaly_detection(self):
        s = pd.Series([10, 10, 10, 10, 100, 10, 10, 10])
        mean = s.mean()
        std = s.std()
        anomalies = abs(s - mean) > 2 * std
        assert anomalies.sum() == 1
