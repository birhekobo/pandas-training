"""
Module 8 Solution: Data Manipulation
-------------------------------------
Apply, map, transform, filtering, sorting, and column operations.
"""

from typing import Callable
import pandas as pd
import numpy as np

import os

print("=" * 60)
print("TASK 1: Load and Prepare")
print("=" * 60)

sales_path: str = os.path.join('..', 'datasets', 'sales', 'sales_data.csv')
df: pd.DataFrame = pd.read_csv(sales_path, parse_dates=['date'])
print(f"Shape: {df.shape}")
print(f"First 2 rows:\n{df.head(2)}")

print("\n" + "=" * 60)
print("TASK 2: Using apply()")
print("=" * 60)

df['revenue_category'] = df['total_revenue'].apply(
    lambda x: 'High' if x > df['total_revenue'].median() else 'Low'
)
print(f"Revenue categories:\n{df['revenue_category'].value_counts()}")

def profit_margin(row: pd.Series) -> float:
    return (row['profit'] / row['total_revenue']) * 100 if row['total_revenue'] > 0 else 0

df['profit_margin_pct'] = df.apply(profit_margin, axis=1).round(2)
print(f"\nProfit margin (first 5):\n{df[['total_revenue', 'profit', 'profit_margin_pct']].head()}")

print("\n" + "=" * 60)
print("TASK 3: Using map() for Column Mapping")
print("=" * 60)

region_map: dict = {
    'North': 'N', 'South': 'S', 'East': 'E', 'West': 'W'
}
df['region_code'] = df['region'].map(region_map)
print(f"Region codes:\n{df[['region', 'region_code']].drop_duplicates()}")

discount_map: Callable[[float], str] = lambda x: (
    'High' if x > 20 else ('Medium' if x > 10 else 'Low')
)
df['discount_level'] = df['discount_pct'].map(discount_map)
print(f"\nDiscount levels:\n{df['discount_level'].value_counts()}")

print("\n" + "=" * 60)
print("TASK 4: Using transform()")
print("=" * 60)

df['revenue_pct_of_region'] = (
    df.groupby('region')['total_revenue']
    .transform(lambda x: (x / x.sum()) * 100)
    .round(2)
)
print(f"Revenue % of region (first 5):\n"
      f"{df[['region', 'total_revenue', 'revenue_pct_of_region']].head()}")

df['z_score_profit'] = (
    df.groupby('category')['profit']
    .transform(lambda x: (x - x.mean()) / x.std())
    .round(3)
)
print(f"\nProfit Z-score by category (first 5):\n"
      f"{df[['category', 'profit', 'z_score_profit']].head()}")

print("\n" + "=" * 60)
print("TASK 5: Filtering with .loc and .query")
print("=" * 60)

high_value: pd.DataFrame = df.loc[
    (df['total_revenue'] > 500) & (df['profit'] > 100)
]
print(f"High value transactions (revenue > 500, profit > 100): {len(high_value)}")

query_result: pd.DataFrame = df.query(
    'region == "North" and total_revenue > 300 and discount_pct < 15'
)
print(f"Query result (North, revenue > 300, discount < 15%): {len(query_result)}")

print("\n" + "=" * 60)
print("TASK 6: Sorting and Ranking")
print("=" * 60)

df_sorted: pd.DataFrame = df.sort_values(
    ['region', 'total_revenue'], ascending=[True, False]
)
print(f"Sorted by region asc, revenue desc:\n{df_sorted[['region', 'total_revenue']].head(8)}")

df['revenue_rank'] = df.groupby('region')['total_revenue'].rank(method='dense', ascending=False)
top_per_region: pd.DataFrame = df[df['revenue_rank'] <= 3].sort_values(['region', 'revenue_rank'])
print(f"\nTop 3 by region:\n{top_per_region[['region', 'total_revenue', 'revenue_rank']]}")

print("\nAll data manipulation tasks completed successfully.")
