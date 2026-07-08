"""
Module 15 Solution: Comprehensive Exercises
--------------------------------------------
Demonstrates mastery of all Pandas concepts through comprehensive exercises.
"""

from typing import List, Optional, Dict, Any
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 120

import os

print("=" * 70)
print("EXERCISE 1: DATA WRANGLING PIPELINE")
print("=" * 70)

sales_path: str = os.path.join('..', 'datasets', 'sales', 'sales_data.csv')
df: pd.DataFrame = pd.read_csv(sales_path, parse_dates=['date'])
print(f"Shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")

df = df.drop_duplicates()
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['quarter'] = df['date'].dt.quarter

filtered: pd.DataFrame = df.query('total_revenue > 100 and region == "North"')
print(f"Filtered: {len(filtered)} rows")

df_sorted: pd.DataFrame = df.sort_values(['date', 'total_revenue'], ascending=[False, True])

print("\n" + "=" * 70)
print("EXERCISE 2: AGGREGATION AND PIVOT")
print("=" * 70)

region_stats: pd.DataFrame = df.groupby('region')['total_revenue'].agg(['sum', 'mean', 'std']).round(2)
print(f"Region stats:\n{region_stats}\n")

cat_region: pd.DataFrame = df.groupby(['category', 'region'])['profit'].sum().round(2)
print(f"Profit by category and region:\n{cat_region}\n")

pivot: pd.DataFrame = pd.pivot_table(df, index='region', columns='category',
                                      values='total_revenue', aggfunc='sum').fillna(0).round(2)
print(f"Pivot table:\n{pivot}\n")

ct: pd.DataFrame = pd.crosstab(df['region'], df['category'], margins=True)
print(f"Crosstab:\n{ct}\n")

best_comb: pd.Series = df.groupby(['region', 'category'])['profit'].mean().idxmax()
print(f"Highest avg profit combination: {best_comb}")

print("\n" + "=" * 70)
print("EXERCISE 3: MERGING AND JOINING")
print("=" * 70)

targets: pd.DataFrame = pd.DataFrame({
    'region': ['North', 'South', 'East', 'West'],
    'target_revenue': [50000, 45000, 55000, 40000]
})
actual_revenue: pd.Series = df.groupby('region')['total_revenue'].sum().reset_index()
actual_revenue.columns = ['region', 'actual_revenue']
merged: pd.DataFrame = pd.merge(actual_revenue, targets, on='region')
merged['variance'] = merged['actual_revenue'] - merged['target_revenue']
print(f"Merged with targets:\n{merged}\n")

best_region: str = merged.loc[merged['variance'].idxmax(), 'region']
print(f"Region exceeding target by most: {best_region}")

print("\n" + "=" * 70)
print("EXERCISE 4: TIME SERIES")
print("=" * 70)

date_range: pd.DatetimeIndex = pd.date_range('2024-01-01', periods=8760, freq='h')
ts: pd.DataFrame = pd.DataFrame({'value': np.random.randn(8760).cumsum() + 100}, index=date_range)
daily: pd.Series = ts.resample('D').mean()
rolling_7d: pd.Series = daily['value'].rolling(window=7).mean()

daily['rolling_mean'] = rolling_7d
daily['rolling_std'] = daily['value'].rolling(window=7).std()
daily['anomaly'] = abs(daily['value'] - daily['rolling_mean']) > 2 * daily['rolling_std']
print(f"Total anomalies detected: {daily['anomaly'].sum()}")

print("\n" + "=" * 70)
print("EXERCISE 5: VISUALIZATION")
print("=" * 70)

fig, axes = plt.subplots(2, 3, figsize=(18, 10))

monthly_revenue: pd.Series = df.groupby(df['date'].dt.to_period('M'))['total_revenue'].sum()
axes[0, 0].plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker='o', color='steelblue')
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].set_title('Monthly Revenue Trend')

df.groupby('region')['total_revenue'].sum().plot(kind='bar', ax=axes[0, 1], color='coral', edgecolor='black')
axes[0, 1].set_title('Revenue by Region')

df.boxplot(column='profit', by='category', ax=axes[0, 2])
axes[0, 2].set_title('Profit by Category')

pivot.plot(kind='bar', ax=axes[1, 0], colormap='Set2', edgecolor='black')
axes[1, 0].set_title('Revenue by Region and Category')
axes[1, 0].legend(title='Category')

axes[1, 1].scatter(df['units'], df['total_revenue'], alpha=0.3, c='steelblue', edgecolor='black')
sns.regplot(data=df, x='units', y='total_revenue', ax=axes[1, 1],
            scatter_kws={'alpha': 0.1}, line_kws={'color': 'red'})
axes[1, 1].set_title('Units vs Revenue')

axes[1, 2].axis('off')

plt.suptitle('Exercise 5: Visualizations', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('comprehensive_exercises.png', dpi=150)
plt.close()
print("All visualizations saved as 'comprehensive_exercises.png'.")

print("\nAll comprehensive exercises completed successfully.")
