"""
Module 9 Solution: Aggregation with Pandas
-------------------------------------------
Complete aggregation solution with GroupBy, pivot tables, crosstabs, and visualization.
"""

from typing import Any
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ===========================================================================
# TASK 1: Load and Explore
# ===========================================================================
print("=" * 70)
print("TASK 1: LOAD AND EXPLORE")
print("=" * 70)

df: pd.DataFrame = pd.read_csv('../datasets/sales/sales_data.csv', parse_dates=['date'])

print(f"Shape: {df.shape}")
print(f"\nFirst 5 rows:\n{df.head()}")
print(f"\nLast 5 rows:\n{df.tail()}")
print(f"\nData info:\n")
df.info()
print(f"\nSummary statistics:\n{df.describe()}")

# Add time-based columns
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['quarter'] = df['date'].dt.quarter

print(f"\nColumns after adding time features: {list(df.columns)}")

# ===========================================================================
# TASK 2: GroupBy — Single and Multiple Categories
# ===========================================================================
print("\n" + "=" * 70)
print("TASK 2: GROUPBY — SINGLE AND MULTIPLE CATEGORIES")
print("=" * 70)

# 1. Total revenue by region
revenue_by_region: pd.Series = df.groupby('region')['total_revenue'].sum().sort_values(ascending=False)
print("1. Total revenue by region:")
print(f"{revenue_by_region}\n")

# 2. Total profit by category
profit_by_category: pd.Series = df.groupby('category')['profit'].sum()
print("2. Total profit by category:")
print(f"{profit_by_category}\n")

# 3. Multiple groupby with agg
multi_group: pd.DataFrame = (
    df.groupby(['region', 'category'])
    .agg(
        total_units=('units', 'sum'),
        avg_unit_price=('unit_price', 'mean'),
        total_revenue=('total_revenue', 'sum'),
        avg_discount=('discount_pct', 'mean')
    )
    .round(2)
)
print("3. Multi-level groupby with aggregation:")
print(f"{multi_group}\n")

# 4. Top 3 most profitable products
top_3_products: pd.DataFrame = (
    df.groupby('product')['profit']
    .sum()
    .sort_values(ascending=False)
    .head(3)
)
print("4. Top 3 most profitable products:")
print(f"{top_3_products}\n")

# ===========================================================================
# TASK 3: Multiple Aggregations per Group
# ===========================================================================
print("=" * 70)
print("TASK 3: MULTIPLE AGGREGATIONS PER GROUP")
print("=" * 70)

# 1. Region aggregations on total_revenue
region_stats: pd.DataFrame = (
    df.groupby('region')['total_revenue']
    .agg(['sum', 'mean', 'std', 'min', 'max', 'count'])
    .round(2)
)
print("1. Region statistics for total_revenue:")
print(f"{region_stats}\n")

# 2. Category aggregations on multiple columns
category_stats: pd.DataFrame = (
    df.groupby('category')
    .agg(
        units_sum=('units', 'sum'),
        units_mean=('units', 'mean'),
        profit_sum=('profit', 'sum'),
        profit_mean=('profit', 'mean'),
        discount_mean=('discount_pct', 'mean'),
        discount_max=('discount_pct', 'max')
    )
    .round(2)
)
print("2. Category statistics for multiple columns:")
print(f"{category_stats}\n")

# 3. Named aggregation (Pandas 0.25+)
named_agg: pd.DataFrame = (
    df.groupby('region')
    .agg(
        revenue_sum=pd.NamedAgg(column='total_revenue', aggfunc='sum'),
        revenue_mean=pd.NamedAgg(column='total_revenue', aggfunc='mean'),
        profit_sum=pd.NamedAgg(column='profit', aggfunc='sum'),
        profit_mean=pd.NamedAgg(column='profit', aggfunc='mean'),
        transaction_count=pd.NamedAgg(column='date', aggfunc='count')
    )
    .round(2)
)
print("3. Named aggregation:")
print(f"{named_agg}\n")

# ===========================================================================
# TASK 4: Pivot Table
# ===========================================================================
print("=" * 70)
print("TASK 4: PIVOT TABLE")
print("=" * 70)

# 1. Basic pivot
pivot_revenue: pd.DataFrame = pd.pivot_table(
    df, index='region', columns='category',
    values='total_revenue', aggfunc='sum'
).fillna(0).round(2)
print("1. Pivot table — revenue by region and category:")
print(f"{pivot_revenue}\n")

# 2. Pivot with margins
pivot_margins: pd.DataFrame = pd.pivot_table(
    df, index='region', columns='category',
    values='total_revenue', aggfunc='sum',
    margins=True, margins_name='Total'
).fillna(0).round(2)
print("2. Pivot table with margins:")
print(f"{pivot_margins}\n")

# 3. Multi-value pivot
pivot_multi: pd.DataFrame = pd.pivot_table(
    df, index='region', columns='category',
    values=['total_revenue', 'units'],
    aggfunc={'total_revenue': 'sum', 'units': 'mean'}
).round(2)
print("3. Multi-value pivot table (revenue sum, units mean):")
print(f"{pivot_multi}\n")

# 4. Heatmap visualization
plt.figure(figsize=(10, 6))
sns.heatmap(pivot_revenue, annot=True, fmt='.0f', cmap='YlOrRd', linewidths=0.5)
plt.title('Total Revenue by Region and Category', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('pivot_heatmap.png', dpi=150)
plt.close()
print("4. Heatmap saved as 'pivot_heatmap.png'.\n")

# ===========================================================================
# TASK 5: Cross-Tabulation
# ===========================================================================
print("=" * 70)
print("TASK 5: CROSS-TABULATION")
print("=" * 70)

# 1. Frequency crosstab
ct_freq: pd.DataFrame = pd.crosstab(df['region'], df['category'])
print("1. Frequency crosstab — region vs category:")
print(f"{ct_freq}\n")

# 2. Row-normalized crosstab
ct_row_norm: pd.DataFrame = pd.crosstab(df['region'], df['category'], normalize='index').round(4)
print("2. Row-normalized crosstab (proportions):")
print(f"{ct_row_norm}\n")

# 3. Revenue crosstab by quarter
ct_revenue: pd.DataFrame = pd.crosstab(
    df['region'], df['quarter'],
    values=df['total_revenue'], aggfunc='sum'
).fillna(0).round(2)
print("3. Revenue crosstab — region vs quarter:")
print(f"{ct_revenue}\n")

# 4. With margins and normalize='all'
ct_all: pd.DataFrame = pd.crosstab(
    df['region'], df['category'],
    normalize='all', margins=True
).round(4)
print("4. Crosstab with margins, normalize='all':")
print(f"{ct_all}\n")

# ===========================================================================
# TASK 6: Visualize Aggregated Results
# ===========================================================================
print("=" * 70)
print("TASK 6: VISUALIZE AGGREGATED RESULTS")
print("=" * 70)

sns.set_style('whitegrid')

# 1. Bar chart: Revenue by region
fig1, ax1 = plt.subplots(figsize=(8, 5))
revenue_by_region.plot(kind='bar', color='steelblue', edgecolor='black', ax=ax1)
ax1.set_title('Total Revenue by Region', fontsize=14, fontweight='bold')
ax1.set_xlabel('Region')
ax1.set_ylabel('Total Revenue')
ax1.tick_params(axis='x', rotation=0)
plt.tight_layout()
plt.savefig('revenue_by_region.png', dpi=150)
plt.close()
print("1. Bar chart saved as 'revenue_by_region.png'.")

# 2. Stacked bar chart: Revenue by region and category
fig2, ax2 = plt.subplots(figsize=(10, 6))
pivot_revenue.plot(kind='bar', stacked=True, colormap='Set2', edgecolor='black', ax=ax2)
ax2.set_title('Revenue by Region and Category (Stacked)', fontsize=14, fontweight='bold')
ax2.set_xlabel('Region')
ax2.set_ylabel('Total Revenue')
ax2.legend(title='Category')
ax2.tick_params(axis='x', rotation=0)
plt.tight_layout()
plt.savefig('revenue_stacked.png', dpi=150)
plt.close()
print("2. Stacked bar chart saved as 'revenue_stacked.png'.")

# 3. Pie chart: Profit share by category
fig3, ax3 = plt.subplots(figsize=(8, 8))
colors = ['#ff9999', '#66b3ff', '#99ff99']
profit_by_category.plot(
    kind='pie', autopct='%1.1f%%', startangle=90,
    colors=colors, explode=[0.05, 0.05, 0.05],
    shadow=True, ax=ax3
)
ax3.set_title('Profit Share by Category', fontsize=14, fontweight='bold')
ax3.set_ylabel('')
plt.tight_layout()
plt.savefig('profit_pie.png', dpi=150)
plt.close()
print("3. Pie chart saved as 'profit_pie.png'.")

# 4. Bonus: Monthly revenue trend
monthly_revenue: pd.Series = df.groupby(df['date'].dt.to_period('M'))['total_revenue'].sum()
fig4, ax4 = plt.subplots(figsize=(12, 5))
monthly_revenue.plot(kind='line', marker='o', color='coral', linewidth=2, ax=ax4)
ax4.set_title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
ax4.set_xlabel('Date')
ax4.set_ylabel('Total Revenue')
ax4.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('monthly_revenue_trend.png', dpi=150)
plt.close()
print("4. Bonus: Monthly revenue trend saved as 'monthly_revenue_trend.png'.")

print("\nAll aggregation tasks completed successfully.")
