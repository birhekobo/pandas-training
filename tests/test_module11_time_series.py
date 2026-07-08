import pytest
import pandas as pd
import numpy as np

class TestDatetimeParsing:
    def test_to_datetime(self):
        s = pd.Series(['2024-01-15', '2024-02-20', '2024-03-10'])
        result = pd.to_datetime(s)
        assert pd.api.types.is_datetime64_any_dtype(result)
        assert result.iloc[0].month == 1
        assert result.iloc[1].day == 20

    def test_invalid_date_parsing(self):
        s = pd.Series(['2024-01-15', 'not_a_date', '2024-03-10'])
        result = pd.to_datetime(s, errors='coerce')
        assert pd.isna(result.iloc[1])

class TestDateRange:
    def test_date_range_daily(self):
        dr = pd.date_range('2024-01-01', '2024-01-10', freq='D')
        assert len(dr) == 10
        assert dr[0] == pd.Timestamp('2024-01-01')
        assert dr[-1] == pd.Timestamp('2024-01-10')

    def test_date_range_monthly(self):
        dr = pd.date_range('2024-01-01', periods=6, freq='ME')
        assert len(dr) == 6
        assert dr[0].month == 1
        assert dr[-1].month == 6

class TestResampling:
    def test_resample_mean(self):
        dates = pd.date_range('2024-01-01', periods=10, freq='D')
        df = pd.DataFrame({'Value': range(10)}, index=dates)
        weekly = df.resample('W').mean()
        assert len(weekly) > 0

    def test_resample_sum(self):
        dates = pd.date_range('2024-01-01', periods=31, freq='D')
        df = pd.DataFrame({'Sales': [1] * 31}, index=dates)
        monthly = df.resample('ME').sum()
        assert monthly.iloc[0, 0] == 31

class TestRolling:
    def test_rolling_mean(self):
        s = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = s.rolling(window=3).mean()
        assert pd.isna(result.iloc[0])
        assert pd.isna(result.iloc[1])
        assert result.iloc[2] == 2.0

    def test_rolling_window(self):
        s = pd.Series([1, 2, 3, 4, 5])
        result = s.rolling(window=2).sum()
        assert result.iloc[1] == 3.0
        assert result.iloc[2] == 5.0

class TestShiftDiff:
    def test_shift(self):
        s = pd.Series([10, 20, 30, 40, 50])
        result = s.shift(1)
        assert pd.isna(result.iloc[0])
        assert result.iloc[1] == 10.0

    def test_diff(self):
        s = pd.Series([10, 20, 30, 40, 50])
        result = s.diff()
        assert pd.isna(result.iloc[0])
        assert result.iloc[1] == 10.0

    def test_pct_change(self):
        s = pd.Series([100, 110, 121])
        result = s.pct_change()
        assert pd.isna(result.iloc[0])
        assert pytest.approx(result.iloc[1], 0.01) == 0.10
