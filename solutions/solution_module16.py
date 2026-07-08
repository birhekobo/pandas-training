"""
Module 16 Solution: Capstone Project
--------------------------------------
End-to-end analysis: climate and agriculture yield data.
Uses the agriculture dataset from datasets/agriculture/.
"""

from typing import Dict, List, Tuple, Any, Optional
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 120
np.random.seed(42)

OUTPUT_DIR: Path = Path('capstone_output')
OUTPUT_DIR.mkdir(exist_ok=True)

# ===================================================================
# PART 1: DATA LOADING AND INSPECTION
# ===================================================================
print("=" * 70)
print("PART 1: DATA LOADING AND INSPECTION")
print("=" * 70)

import os
data_path: str = os.path.join('..', 'datasets', 'agriculture', 'agriculture_data.csv')
df: pd.DataFrame = pd.read_csv(data_path, parse_dates=['date'])

print(f"Shape: {df.shape}")
print(f"\nColumns: {list(df.columns)}")
print(f"\nDtypes:\n{df.dtypes}")
print(f"\nSummary:\n{df.describe()}")
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"\nMissing %:\n{(df.isnull().mean() * 100).round(2)}")
print(f"\nFirst 5:\n{df.head()}")
print(f"\nLast 5:\n{df.tail()}")

# ===================================================================
# PART 2: DATA CLEANING
# ===================================================================
print("\n" + "=" * 70)
print("PART 2: DATA CLEANING")
print("=" * 70)

cleaning_log: List[Dict[str, Any]] = []

numeric_cols: List[str] = df.select_dtypes(include=[np.number]).columns.tolist()
for col in numeric_cols:
    if col in ['year']:
        continue
    n_missing: int = df[col].isna().sum()
    if n_missing > 0:
        df[col] = df[col].fillna(df[col].median())
        cleaning_log.append({'col': col, 'action': 'fillna(median)', 'count': n_missing})

df = df.drop_duplicates()
cleaning_log.append({'action': 'drop_duplicates', 'count': 'all'})

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

def remove_outliers_iqr(df: pd.DataFrame, col: str) -> pd.DataFrame:
    Q1: float = df[col].quantile(0.25)
    Q3: float = df[col].quantile(0.75)
    IQR: float = Q3 - Q1
    lower: float = Q1 - 1.5 * IQR
    upper: float = Q3 + 1.5 * IQR
    outliers: int = ((df[col] < lower) | (df[col] > upper)).sum()
    df[col] = df[col].clip(lower, upper)
    return df, outliers

for col in ['yield_tons_per_ha', 'precipitation_mm']:
    df, n_out = remove_outliers_iqr(df, col)
    cleaning_log.append({'col': col, 'action': 'clip(IQR)', 'count': n_out})

print("Cleaning log:")
for entry in cleaning_log:
    print(f"  {entry}")

# ===================================================================
# PART 3: EXPLORATORY DATA ANALYSIS
# ===================================================================
print("\n" + "=" * 70)
print("PART 3: EXPLORATORY DATA ANALYSIS")
print("=" * 70)

grouped: pd.DataFrame = df.groupby(['region', 'crop'])['yield_tons_per_ha'].agg(['mean', 'std', 'count']).round(2)
print(f"Grouped stats:\n{grouped}\n")

top5: pd.Series = df.groupby(['region', 'crop'])['yield_tons_per_ha'].mean().nlargest(5)
print(f"Top 5 region-crop combinations:\n{top5}\n")

corr: pd.DataFrame = df.select_dtypes(include=[np.number]).corr().round(3)
print(f"Correlation matrix:\n{corr}\n")

pivot_yield: pd.DataFrame = pd.pivot_table(df, index='region', columns='year',
                                            values='yield_tons_per_ha', aggfunc='mean').round(2)
print(f"Pivot table (mean yield):\n{pivot_yield}\n")

ct: pd.DataFrame = pd.crosstab(df['region'], df['pesticide_use'])
print(f"Crosstab region vs pesticide:\n{ct}\n")

# ===================================================================
# PART 4: TIME SERIES ANALYSIS
# ===================================================================
print("=" * 70)
print("PART 4: TIME SERIES ANALYSIS")
print("=" * 70)

df_ts: pd.DataFrame = df.set_index('date').sort_index()
yearly_yield: pd.Series = df_ts['yield_tons_per_ha'].resample('Y').mean()
yearly_yield_rolling: pd.Series = yearly_yield.rolling(window=3, min_periods=1).mean()
yoy_change: pd.Series = yearly_yield.pct_change() * 100

print(f"Yearly yield:\n{yearly_yield}\n")
print(f"3-year rolling mean:\n{yearly_yield_rolling}\n")
print(f"YoY change (%):\n{yoy_change}\n")

# ===================================================================
# PART 5: FEATURE ENGINEERING
# ===================================================================
print("=" * 70)
print("PART 5: FEATURE ENGINEERING")
print("=" * 70)

df['yield_category'] = pd.cut(df['yield_tons_per_ha'], bins=3,
                               labels=['Low', 'Medium', 'High'])
print(f"Yield categories:\n{df['yield_category'].value_counts()}\n")

df['temp_anomaly'] = df.groupby('region')['temperature_c'].transform(
    lambda x: x - x.mean()
)
print(f"Temp anomaly (first 5):\n{df[['region', 'temperature_c', 'temp_anomaly']].head()}\n")

df['fertilizer_efficiency'] = (df['yield_tons_per_ha'] / df['fertilizer_kg']).replace([np.inf, -np.inf], np.nan)
print(f"Fertilizer efficiency (first 5):\n{df[['fertilizer_kg', 'yield_tons_per_ha', 'fertilizer_efficiency']].head()}\n")

# ===================================================================
# PART 6: VISUALIZATION
# ===================================================================
print("=" * 70)
print("PART 6: VISUALIZATION")
print("=" * 70)

fig1, ax1 = plt.subplots(figsize=(12, 5))
ax1.plot(yearly_yield.index.year, yearly_yield.values, marker='o', color='steelblue', linewidth=2)
ax1.set_title('Yield Trend Over Time', fontsize=14, fontweight='bold')
ax1.set_xlabel('Year')
ax1.set_ylabel('Yield (tons/ha)')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'yield_trend.png', dpi=150)
plt.close()
print("1. Yield trend saved.")

fig2, ax2 = plt.subplots(figsize=(8, 5))
df.groupby('region')['yield_tons_per_ha'].mean().sort_values().plot(
    kind='barh', ax=ax2, color='forestgreen', edgecolor='black')
ax2.set_title('Average Yield by Region', fontsize=14, fontweight='bold')
ax2.set_xlabel('Yield (tons/ha)')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'yield_by_region.png', dpi=150)
plt.close()
print("2. Yield by region saved.")

fig3, ax3 = plt.subplots(figsize=(10, 8))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            linewidths=0.5, square=True, ax=ax3)
ax3.set_title('Correlation Matrix', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'correlation_heatmap.png', dpi=150)
plt.close()
print("3. Correlation heatmap saved.")

fig4, ax4 = plt.subplots(figsize=(10, 6))
sns.regplot(data=df, x='temperature_c', y='yield_tons_per_ha',
            scatter_kws={'alpha': 0.3}, line_kws={'color': 'red'}, ax=ax4)
ax4.set_title('Yield vs Temperature', fontsize=14, fontweight='bold')
ax4.set_xlabel('Temperature (°C)')
ax4.set_ylabel('Yield (tons/ha)')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'yield_vs_temperature.png', dpi=150)
plt.close()
print("4. Yield vs temperature saved.")

fig5, ax5 = plt.subplots(figsize=(8, 6))
df.boxplot(column='yield_tons_per_ha', by='crop', ax=ax5, patch_artist=True)
ax5.set_title('Yield Distribution by Crop Type', fontsize=14, fontweight='bold')
ax5.set_xlabel('Crop')
ax5.set_ylabel('Yield (tons/ha)')
plt.suptitle('')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'yield_by_crop.png', dpi=150)
plt.close()
print("5. Yield by crop saved.")

# ===================================================================
# PART 7: SUMMARY AND INSIGHTS
# ===================================================================
print("\n" + "=" * 70)
print("PART 7: SUMMARY AND INSIGHTS")
print("=" * 70)

print(f"Mean yield: {df['yield_tons_per_ha'].mean():.2f} tons/ha")
print(f"Median yield: {df['yield_tons_per_ha'].median():.2f} tons/ha")
print(f"Std yield: {df['yield_tons_per_ha'].std():.2f} tons/ha")

best_region: str = df.groupby('region')['yield_tons_per_ha'].mean().idxmax()
worst_region: str = df.groupby('region')['yield_tons_per_ha'].mean().idxmin()
print(f"Best region: {best_region}")
print(f"Worst region: {worst_region}")

corr_with_yield: pd.Series = corr['yield_tons_per_ha'].drop('yield_tons_per_ha')
most_correlated: str = corr_with_yield.abs().idxmax()
print(f"Most correlated with yield: {most_correlated} (r={corr_with_yield[most_correlated]:.3f})")

print("\n--- Recommendations ---")
print("1. Focus on improving practices in the lowest-yielding region.")
print(f"2. {most_correlated} has the strongest correlation with yield — prioritize this factor.")
print("3. Consider precision agriculture to optimize fertilizer efficiency.")

print("\nCapstone project completed successfully.")
