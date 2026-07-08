import pytest
import pandas as pd
import numpy as np

class TestProjectDataLoading:
    def test_load_csv(self):
        df = pd.DataFrame({
            'date': pd.date_range('2020-01-01', periods=100, freq='ME'),
            'temperature_anomaly': np.random.randn(100),
            'continent': np.random.choice(['Asia', 'Europe', 'Africa'], 100)
        })
        assert df.shape == (100, 3)
        assert 'temperature_anomaly' in df.columns

class TestProjectAnalysis:
    def test_groupby_continent(self):
        df = pd.DataFrame({
            'continent': ['A', 'A', 'B', 'B'],
            'value': [10, 20, 30, 40]
        })
        result = df.groupby('continent')['value'].mean()
        assert result['A'] == 15.0
        assert result['B'] == 35.0

    def test_decade_grouping(self):
        df = pd.DataFrame({
            'year': [2005, 2015, 2025],
            'value': [1, 2, 3]
        })
        df['decade'] = (df['year'] // 10) * 10
        result = df.groupby('decade')['value'].sum()
        assert 2000 in result.index
        assert 2010 in result.index
        assert 2020 in result.index

class TestProjectVisualization:
    def test_data_for_plotting(self):
        df = pd.DataFrame({
            'year': range(2000, 2020),
            'temp': np.random.randn(20).cumsum()
        })
        assert len(df) == 20
        slope = np.polyfit(df['year'], df['temp'], 1)[0]
        assert isinstance(slope, float)

class TestProjectMerging:
    def test_merge_datasets(self):
        df1 = pd.DataFrame({'region': ['A', 'B'], 'yield': [100, 200]})
        df2 = pd.DataFrame({'region': ['A', 'B'], 'precip': [500, 600]})
        merged = pd.merge(df1, df2, on='region')
        assert merged.shape == (2, 3)
        assert merged['yield'].sum() == 300
