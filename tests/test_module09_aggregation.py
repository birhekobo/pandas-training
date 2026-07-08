import pytest
import pandas as pd
import numpy as np

class TestGroupBy:
    def test_groupby_single_column(self):
        df = pd.DataFrame({'Region': ['A', 'A', 'B', 'B'], 'Sales': [100, 200, 300, 400]})
        result = df.groupby('Region')['Sales'].mean()
        assert result['A'] == 150.0
        assert result['B'] == 350.0

    def test_groupby_multiple_columns(self):
        df = pd.DataFrame({
            'Region': ['A', 'A', 'B', 'B'],
            'Category': ['X', 'Y', 'X', 'Y'],
            'Sales': [100, 200, 300, 400]
        })
        result = df.groupby(['Region', 'Category'])['Sales'].sum()
        assert result['A', 'X'] == 100
        assert result['B', 'Y'] == 400

class TestAggregate:
    def test_multiple_agg_functions(self):
        df = pd.DataFrame({'Region': ['A', 'A', 'B', 'B'], 'Sales': [100, 200, 300, 400]})
        result = df.groupby('Region')['Sales'].agg(['sum', 'mean', 'count'])
        assert result.loc['A', 'sum'] == 300
        assert result.loc['B', 'mean'] == 350.0

    def test_agg_dict(self):
        df = pd.DataFrame({
            'Region': ['A', 'A', 'B', 'B'],
            'Sales': [100, 200, 300, 400],
            'Quantity': [1, 2, 3, 4]
        })
        result = df.groupby('Region').agg({'Sales': 'sum', 'Quantity': 'mean'})
        assert result.loc['A', 'Sales'] == 300
        assert result.loc['A', 'Quantity'] == 1.5

class TestPivotTable:
    def test_basic_pivot_table(self):
        df = pd.DataFrame({
            'Region': ['A', 'A', 'B', 'B'],
            'Category': ['X', 'Y', 'X', 'Y'],
            'Sales': [100, 200, 300, 400]
        })
        pivot = pd.pivot_table(df, values='Sales', index='Region', columns='Category', aggfunc='sum')
        assert pivot.loc['A', 'X'] == 100
        assert pivot.loc['B', 'Y'] == 400

    def test_pivot_with_margins(self):
        df = pd.DataFrame({
            'Region': ['A', 'A', 'B', 'B'],
            'Category': ['X', 'Y', 'X', 'Y'],
            'Sales': [100, 200, 300, 400]
        })
        pivot = pd.pivot_table(df, values='Sales', index='Region', columns='Category',
                               aggfunc='sum', margins=True, margins_name='Total')
        assert pivot.loc['A', 'Total'] == 300

class TestCrosstab:
    def test_crosstab_frequency(self):
        region = ['A', 'A', 'B', 'B']
        category = ['X', 'Y', 'X', 'Y']
        ct = pd.crosstab(region, category)
        assert ct.loc['A', 'X'] == 1
        assert ct.loc['B', 'Y'] == 1

    def test_crosstab_normalize(self):
        region = ['A', 'A', 'B', 'B']
        category = ['X', 'Y', 'X', 'Y']
        ct = pd.crosstab(region, category, normalize='index')
        assert ct.loc['A', 'X'] == 0.5
