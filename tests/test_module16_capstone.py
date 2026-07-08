import pytest
import pandas as pd
import numpy as np

class TestDataLoading:
    def test_load_and_validate(self):
        df = pd.DataFrame({
            'region': np.random.choice(['North', 'South'], 50),
            'crop': np.random.choice(['Maize', 'Wheat'], 50),
            'yield_tons_per_ha': np.random.uniform(1, 12, 50),
            'temperature_c': np.random.normal(25, 5, 50),
            'precipitation_mm': np.random.exponential(5, 50),
        })
        assert df.shape[0] == 50
        assert df['yield_tons_per_ha'].min() >= 1
        assert df['yield_tons_per_ha'].max() <= 12

class TestDataCleaning:
    def test_handle_missing(self):
        df = pd.DataFrame({'A': [1, None, 3], 'B': [None, 5, 6]})
        for col in df.columns:
            df[col] = df[col].fillna(df[col].median())
        assert df.isnull().sum().sum() == 0

    def test_outlier_clipping(self):
        s = pd.Series([1, 2, 3, 4, 5, 100])
        Q1, Q3 = s.quantile(0.25), s.quantile(0.75)
        IQR = Q3 - Q1
        lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
        clipped = s.clip(lower, upper)
        assert clipped.max() < 100

class TestFeatureEngineering:
    def test_cut_binning(self):
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9])
        bins = pd.cut(s, bins=3, labels=['Low', 'Medium', 'High'])
        assert bins.nunique() == 3

    def test_temp_anomaly(self):
        df = pd.DataFrame({
            'region': ['A', 'A', 'B', 'B'],
            'temp': [20, 30, 10, 20]
        })
        df['anomaly'] = df.groupby('region')['temp'].transform(lambda x: x - x.mean())
        assert df['anomaly'].sum() == pytest.approx(0, abs=0.01)

class TestAnalysis:
    def test_groupby_stats(self):
        df = pd.DataFrame({
            'region': ['A', 'A', 'B', 'B'],
            'crop': ['X', 'Y', 'X', 'Y'],
            'yield': [5, 6, 7, 8]
        })
        result = df.groupby(['region', 'crop'])['yield'].mean()
        assert result['A', 'X'] == 5
        assert result['B', 'Y'] == 8

    def test_correlation(self):
        df = pd.DataFrame({
            'temp': [10, 20, 30, 40, 50],
            'yield': [1, 2, 3, 4, 5]
        })
        corr = df.corr()
        assert abs(corr.loc['temp', 'yield'] - 1.0) < 0.01

class TestTimeSeries:
    def test_rolling_mean(self):
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = s.rolling(3, min_periods=1).mean()
        assert result.iloc[0] == 1.0
        assert result.iloc[2] == 2.0

    def test_pct_change(self):
        s = pd.Series([100, 110, 121])
        result = s.pct_change()
        assert result.iloc[0] != result.iloc[0]
        assert pytest.approx(result.iloc[1], 0.01) == 0.10
