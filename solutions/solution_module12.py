"""
Module 12 Solution: Visualization
----------------------------------
Create publication-quality visualizations using Pandas, Matplotlib, and Seaborn.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 120

import os

print("=" * 60)
print("TASK 1: Load and Prepare Data")
print("=" * 60)

sales_path: str = os.path.join('..', 'datasets', 'sales', 'sales_data.csv')
df: pd.DataFrame = pd.read_csv(sales_path, parse_dates=['date'])
df['month'] = df['date'].dt.to_period('M')
print(f"Data loaded: {df.shape}")

print("\n" + "=" * 60)
print("TASK 2: Line and Bar Charts")
print("=" * 60)

monthly_revenue: pd.Series = df.groupby('month')['total_revenue'].sum()
fig1, ax1 = plt.subplots(figsize=(12, 5))
ax1.plot(monthly_revenue.index.astype(str), monthly_revenue.values,
         color='steelblue', marker='o', linewidth=2, markersize=5)
ax1.set_title('Monthly Total Revenue', fontsize=14, fontweight='bold')
ax1.set_xlabel('Month')
ax1.set_ylabel('Total Revenue')
ax1.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig('line_monthly_revenue.png', dpi=150)
plt.close()
print("1. Line chart saved as 'line_monthly_revenue.png'.")

revenue_by_region: pd.Series = df.groupby('region')['total_revenue'].sum().sort_values()
fig2, ax2 = plt.subplots(figsize=(8, 5))
colors: List[str] = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
ax2.barh(revenue_by_region.index, revenue_by_region.values, color=colors, edgecolor='black')
ax2.set_title('Total Revenue by Region', fontsize=14, fontweight='bold')
ax2.set_xlabel('Total Revenue')
for i, v in enumerate(revenue_by_region.values):
    ax2.text(v + 10, i, f'{v:,.0f}', va='center', fontsize=10)
plt.tight_layout()
plt.savefig('bar_revenue_by_region.png', dpi=150)
plt.close()
print("2. Bar chart saved as 'bar_revenue_by_region.png'.")

print("\n" + "=" * 60)
print("TASK 3: Distribution Plots")
print("=" * 60)

fig3, axes3 = plt.subplots(2, 2, figsize=(14, 10))
axes3[0, 0].hist(df['total_revenue'], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
axes3[0, 0].set_title('Total Revenue Distribution')
axes3[0, 0].set_xlabel('Total Revenue')
axes3[0, 0].set_ylabel('Frequency')

df.boxplot(column='profit', by='region', ax=axes3[0, 1])
axes3[0, 1].set_title('Profit by Region')
axes3[0, 1].set_xlabel('Region')

for i, cat in enumerate(df['category'].unique()):
    subset: pd.DataFrame = df[df['category'] == cat]
    axes3[1, 0].hist(subset['unit_price'], bins=15, alpha=0.5, label=cat, edgecolor='black')
axes3[1, 0].set_title('Unit Price by Category')
axes3[1, 0].set_xlabel('Unit Price')
axes3[1, 0].legend()

sns.kdeplot(data=df, x='total_revenue', hue='region', ax=axes3[1, 1])
axes3[1, 1].set_title('Revenue KDE by Region')

plt.suptitle('Distribution Plots', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('distribution_plots.png', dpi=150)
plt.close()
print("3. Distribution plots saved as 'distribution_plots.png'.")

print("\n" + "=" * 60)
print("TASK 4: Scatter and Correlation")
print("=" * 60)

fig4, axes4 = plt.subplots(1, 3, figsize=(18, 5))
axes4[0].scatter(df['total_revenue'], df['profit'], alpha=0.5, c='steelblue', edgecolor='black')
axes4[0].set_title('Revenue vs Profit')
axes4[0].set_xlabel('Total Revenue')
axes4[0].set_ylabel('Profit')

sns.regplot(data=df, x='total_revenue', y='profit', ax=axes4[1],
            scatter_kws={'alpha': 0.3}, line_kws={'color': 'red'})
axes4[1].set_title('Revenue vs Profit (with Regression)')

numeric_cols: List[str] = df.select_dtypes(include=[np.number]).columns.tolist()
if 'month' in numeric_cols:
    numeric_cols.remove('month')
corr: pd.DataFrame = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            ax=axes4[2], linewidths=0.5, square=True)
axes4[2].set_title('Correlation Heatmap')

plt.tight_layout()
plt.savefig('scatter_correlation.png', dpi=150)
plt.close()
print("4. Scatter and correlation plots saved as 'scatter_correlation.png'.")

print("\n" + "=" * 60)
print("TASK 5: Customization and Final Touches")
print("=" * 60)

fig5, ax5 = plt.subplots(figsize=(10, 6))
category_revenue: pd.Series = df.groupby('category')['total_revenue'].sum()
wedges, texts, autotexts = ax5.pie(
    category_revenue.values, labels=category_revenue.index,
    autopct='%1.1f%%', startangle=90,
    colors=sns.color_palette('Set2'),
    explode=[0.05] * len(category_revenue),
    shadow=True
)
ax5.set_title('Revenue Share by Category', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('pie_revenue_category.png', dpi=150)
plt.close()
print("5. Pie chart saved as 'pie_revenue_category.png'.")

print("\nAll visualization tasks completed successfully.")
