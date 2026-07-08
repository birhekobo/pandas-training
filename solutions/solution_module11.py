"""
Module 11 Solution: Time Series Analysis with Pandas
-----------------------------------------------------
Complete time series analysis: resampling, rolling statistics,
seasonal decomposition, and multi-station comparison.
"""

from typing import Optional
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import seasonal_decompose

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 100

# ===========================================================================
# TASK 1: Load and Prepare the Data
# ===========================================================================
print("=" * 70)
print("TASK 1: LOAD AND PREPARE THE DATA")
print("=" * 70)

import os
dataset_path: str = os.path.join('..', 'datasets', 'climate_ndvi_timeseries.csv')
df: pd.DataFrame = pd.read_csv(dataset_path)

# Parse dates and set index
df['date'] = pd.to_datetime(df['date'])
df = df.set_index('date').sort_index()

print(f"Shape: {df.shape}")
print(f"Date range: {df.index.min()} to {df.index.max()}")
print(f"Number of unique dates: {df.index.nunique()}")
print(f"\nFirst 5 rows:\n{df.head()}")
print(f"\nLast 5 rows:\n{df.tail()}")

# Check for missing dates
full_date_range: pd.DatetimeIndex = pd.date_range(start=df.index.min(), end=df.index.max(), freq='D')
missing_dates: int = len(full_date_range.difference(df.index))
print(f"\nMissing dates in range: {missing_dates}")

# Handle missing values
# Forward fill up to 3 consecutive, then linear interpolate for larger gaps
n_before_fill: int = df.isna().sum().sum()
for col in df.select_dtypes(include=[np.number]).columns:
    df[col] = df[col].fillna(method='ffill', limit=3)
n_after_ffill: int = df.isna().sum().sum()
df = df.interpolate(method='linear')
n_after_interp: int = df.isna().sum().sum()
# Drop any remaining NaN rows
n_before_drop: int = len(df)
df = df.dropna()
n_after_drop: int = len(df)

print(f"\nMissing values: {n_before_fill} -> after ffill: {n_after_ffill}"
      f" -> after interpolation: {n_after_interp}"
      f" -> after dropna: {n_after_drop - n_before_drop + n_after_interp}")

print(f"Final shape after cleaning: {df.shape}")
print(f"\nData types:\n{df.dtypes}")

# ===========================================================================
# TASK 2: Resample to Monthly and Yearly
# ===========================================================================
print("\n" + "=" * 70)
print("TASK 2: RESAMPLE TO MONTHLY AND YEARLY")
print("=" * 70)

# Monthly means
monthly: pd.DataFrame = df.resample('M').mean()
print(f"Monthly resample shape: {monthly.shape}")
print(f"Monthly head:\n{monthly.head()}\n")

# Yearly aggregation
yearly: pd.DataFrame = df.resample('Y').agg({
    'temperature': 'mean',
    'precipitation': 'sum',
    'ndvi': 'mean',
    'lst_day': 'mean',
    'lst_night': 'mean',
    'soil_moisture': 'mean'
}).round(2)
print(f"Yearly resample:\n{yearly}\n")

# Observations per year
obs_per_year: pd.Series = df.resample('Y').size()
print(f"Observations per year:\n{obs_per_year}\n")

# Subplot comparison (first year for clarity)
year_start: str = '2015'
first_year: pd.DataFrame = df.loc[year_start]
first_year_monthly: pd.DataFrame = monthly.loc[year_start]

fig, axes = plt.subplots(3, 1, figsize=(14, 10), sharex=True)
axes[0].plot(first_year.index, first_year['temperature'], color='gray', alpha=0.5, label='Daily')
axes[0].plot(first_year_monthly.index, first_year_monthly['temperature'],
             color='red', marker='o', linewidth=2, label='Monthly Mean')
axes[0].set_ylabel('Temperature (°C)')
axes[0].set_title('Temperature: Daily vs Monthly Mean (2015)')
axes[0].legend()

axes[1].plot(first_year.index, first_year['ndvi'], color='green', alpha=0.5, label='Daily')
axes[1].plot(first_year_monthly.index, first_year_monthly['ndvi'],
             color='darkgreen', marker='s', linewidth=2, label='Monthly Mean')
axes[1].set_ylabel('NDVI')
axes[1].set_title('NDVI: Daily vs Monthly Mean (2015)')
axes[1].legend()

axes[2].bar(first_year_monthly.index, first_year_monthly['precipitation'],
            color='steelblue', width=20, label='Monthly Total (mean of daily)')
axes[2].set_ylabel('Precipitation (mm)')
axes[2].set_title('Monthly Mean Precipitation (2015)')
axes[2].legend()

plt.tight_layout()
plt.savefig('resample_comparison.png', dpi=150)
plt.close()
print("Resample comparison saved as 'resample_comparison.png'.")

# ===========================================================================
# TASK 3: Rolling Statistics
# ===========================================================================
print("=" * 70)
print("TASK 3: ROLLING STATISTICS")
print("=" * 70)

# 7-day rolling mean
df['temp_rolling_7d'] = df['temperature'].rolling(window=7, center=True).mean()
df['ndvi_rolling_7d'] = df['ndvi'].rolling(window=7, center=True).mean()
print("Added 7-day rolling mean for temperature and NDVI.")

# 30-day rolling statistics
df['temp_rolling_30d'] = df['temperature'].rolling(window=30, center=True).mean()
df['temp_rolling_30d_std'] = df['temperature'].rolling(window=30, center=True).std()
print("Added 30-day rolling mean and std for temperature.")

# Expanding (cumulative) mean for precipitation
df['precip_expanding_mean'] = df['precipitation'].expanding().mean()
print("Added expanding mean for precipitation.")

# Plot rolling means for the year 2020
year_2020: pd.DataFrame = df.loc['2020']
fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(year_2020.index, year_2020['temperature'], color='gray', alpha=0.3,
        label='Daily Temperature', linewidth=0.8)
ax.plot(year_2020.index, year_2020['temp_rolling_7d'], color='orange',
        linewidth=1.5, label='7-day Rolling Mean')
ax.plot(year_2020.index, year_2020['temp_rolling_30d'], color='red',
        linewidth=2, label='30-day Rolling Mean')
ax.fill_between(year_2020.index,
                 year_2020['temp_rolling_30d'] - 2 * year_2020['temp_rolling_30d_std'],
                 year_2020['temp_rolling_30d'] + 2 * year_2020['temp_rolling_30d_std'],
                 color='red', alpha=0.1, label='±2σ Band')
ax.set_title('Temperature with Rolling Means and ±2σ Band (2020)', fontweight='bold')
ax.set_ylabel('Temperature (°C)')
ax.legend()
plt.tight_layout()
plt.savefig('rolling_stats_2020.png', dpi=150)
plt.close()
print("Rolling statistics plot saved as 'rolling_stats_2020.png'.")

# Anomaly detection: temperature > 2 rolling std from rolling mean
anomaly_mask: pd.Series = (
    abs(df['temperature'] - df['temp_rolling_30d']) > 2 * df['temp_rolling_30d_std']
)
anomalies: pd.DataFrame = df[anomaly_mask].copy()
print(f"\nTemperature anomalies detected (exceeding ±2σ): {len(anomalies)} days")
if len(anomalies) > 0:
    print(f"Anomaly date range: {anomalies.index.min()} to {anomalies.index.max()}")

# ===========================================================================
# TASK 4: Seasonal Pattern Analysis
# ===========================================================================
print("\n" + "=" * 70)
print("TASK 4: SEASONAL PATTERN ANALYSIS")
print("=" * 70)

# Seasonal decomposition (use a subset for performance: 3 years)
decomp_data: pd.DataFrame = df['temperature'].dropna()
decomp: seasonal_decompose = seasonal_decompose(decomp_data, model='additive', period=365)
fig_decomp = decomp.plot()
fig_decomp.set_size_inches(14, 10)
plt.suptitle('Temperature Time Series Decomposition', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('seasonal_decomposition.png', dpi=150)
plt.close()
print("Seasonal decomposition saved as 'seasonal_decomposition.png'.")

# Average monthly temperature across all years
df['month'] = df.index.month
monthly_avg: pd.Series = df.groupby('month')['temperature'].mean().round(2)
monthly_std: pd.Series = df.groupby('month')['temperature'].std().round(2)
monthly_stats: pd.DataFrame = pd.DataFrame({'mean': monthly_avg, 'std': monthly_std})
print(f"\nAverage monthly temperature:\n{monthly_stats}")

warmest_month: int = monthly_avg.idxmax()
coldest_month: int = monthly_avg.idxmin()
print(f"\nWarmest month: {warmest_month} ({monthly_avg[warmest_month]:.2f}°C)")
print(f"Coldest month: {coldest_month} ({monthly_avg[coldest_month]:.2f}°C)")

# Boxplot by month
fig, ax = plt.subplots(figsize=(12, 6))
df.boxplot(column='temperature', by='month', ax=ax, patch_artist=True)
ax.set_title('Temperature Distribution by Month', fontweight='bold')
ax.set_xlabel('Month')
ax.set_ylabel('Temperature (°C)')
plt.suptitle('')
plt.tight_layout()
plt.savefig('monthly_temperature_boxplot.png', dpi=150)
plt.close()
print("Monthly temperature boxplot saved as 'monthly_temperature_boxplot.png'.")

# ===========================================================================
# TASK 5: Multi-Station Comparison
# ===========================================================================
print("\n" + "=" * 70)
print("TASK 5: MULTI-STATION COMPARISON")
print("=" * 70)

if 'station_id' in df.columns:
    # Annual comparison by station
    annual_station: pd.DataFrame = (
        df.groupby([df.index.year, 'station_id'])
        .agg(temperature_mean=('temperature', 'mean'),
             precipitation_sum=('precipitation', 'sum'),
             ndvi_mean=('ndvi', 'mean'))
        .round(2)
    )
    print(f"Annual station comparison:\n{annual_station.unstack(level=1).head(10)}\n")

    # Bar chart: Annual precipitation by station
    precip_pivot: pd.DataFrame = annual_station['precipitation_sum'].unstack()
    fig, ax = plt.subplots(figsize=(12, 6))
    precip_pivot.plot(kind='bar', ax=ax, colormap='Set1')
    ax.set_title('Annual Precipitation by Station', fontweight='bold')
    ax.set_xlabel('Year')
    ax.set_ylabel('Total Precipitation (mm)')
    ax.legend(title='Station')
    plt.tight_layout()
    plt.savefig('annual_precipitation_stations.png', dpi=150)
    plt.close()
    print("Annual precipitation by station saved as 'annual_precipitation_stations.png'.")

    # Monthly NDVI by station
    monthly_ndvi: pd.DataFrame = (
        df.groupby(['station_id', df.index.month])['ndvi']
        .mean()
        .unstack(level=0)
        .round(3)
    )
    print(f"Monthly NDVI by station:\n{monthly_ndvi}\n")

    # Line plot: Monthly NDVI by station
    fig, ax = plt.subplots(figsize=(10, 6))
    for station in monthly_ndvi.columns:
        ax.plot(monthly_ndvi.index, monthly_ndvi[station],
                marker='o', label=station, linewidth=2)
    ax.set_title('Monthly NDVI by Station', fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Mean NDVI')
    ax.legend()
    ax.set_xticks(range(1, 13))
    plt.tight_layout()
    plt.savefig('monthly_ndvi_stations.png', dpi=150)
    plt.close()
    print("Monthly NDVI by station saved as 'monthly_ndvi_stations.png'.")

    # Correlation matrix between stations for monthly temperature
    monthly_temp_station: pd.DataFrame = (
        df.groupby([df.index.year, df.index.month, 'station_id'])['temperature']
        .mean()
        .unstack(level=2)
    )
    corr_matrix: pd.DataFrame = monthly_temp_station.corr().round(3)
    print(f"Station temperature correlation:\n{corr_matrix}")

else:
    print("No station_id column — skipping multi-station analysis.")

# ===========================================================================
# TASK 6: Time Series Visualization Portfolio
# ===========================================================================
print("\n" + "=" * 70)
print("TASK 6: TIME SERIES VISUALIZATION PORTFOLIO")
print("=" * 70)

fig, axes = plt.subplots(4, 1, figsize=(16, 18))

# Panel 1: Full temperature time series with 365-day rolling mean
df['temp_rolling_365d'] = df['temperature'].rolling(window=365, center=True).mean()
axes[0].plot(df.index, df['temperature'], color='gray', alpha=0.3, linewidth=0.5, label='Daily')
axes[0].plot(df.index, df['temp_rolling_365d'], color='red', linewidth=2, label='365-day Rolling Mean')
axes[0].set_title('Temperature Time Series (2015–2024)', fontweight='bold')
axes[0].set_ylabel('Temperature (°C)')
axes[0].legend()

# Panel 2: Monthly precipitation bar chart (colored by season)
monthly_precip: pd.DataFrame = df.resample('M')['precipitation'].sum()
season_colors: dict[int, str] = {12: 'navy', 1: 'navy', 2: 'navy',  # Winter
                                  3: 'lightgreen', 4: 'lightgreen', 5: 'lightgreen',  # Spring
                                  6: 'gold', 7: 'gold', 8: 'gold',  # Summer
                                  9: 'orange', 10: 'orange', 11: 'orange'}  # Autumn
colors = [season_colors.get(m, 'gray') for m in monthly_precip.index.month]
axes[1].bar(monthly_precip.index, monthly_precip.values, color=colors, width=20)
axes[1].set_title('Monthly Precipitation (colored by season)', fontweight='bold')
axes[1].set_ylabel('Precipitation (mm)')

# Panel 3: NDVI with anomalies highlighted
df['ndvi_rolling_30d'] = df['ndvi'].rolling(window=30, center=True).mean()
axes[2].plot(df.index, df['ndvi'], color='green', alpha=0.2, linewidth=0.5, label='Daily NDVI')
axes[2].plot(df.index, df['ndvi_rolling_30d'], color='darkgreen', linewidth=1.5, label='30-day Rolling Mean')

# Flag NDVI anomalies
ndvi_low: pd.DataFrame = df[df['ndvi'] < 0.1]
ndvi_high: pd.DataFrame = df[df['ndvi'] > 0.9]
axes[2].scatter(ndvi_low.index, ndvi_low['ndvi'], color='red', s=5, alpha=0.5, label='NDVI < 0.1')
axes[2].scatter(ndvi_high.index, ndvi_high['ndvi'], color='blue', s=5, alpha=0.5, label='NDVI > 0.9')
axes[2].axhline(y=0.1, color='red', linestyle='--', alpha=0.5)
axes[2].axhline(y=0.9, color='blue', linestyle='--', alpha=0.5)
axes[2].set_title('NDVI Time Series with Anomaly Flags', fontweight='bold')
axes[2].set_ylabel('NDVI')
axes[2].legend()

# Panel 4: Year-Month temperature heatmap
pivot_temp: pd.DataFrame = df.pivot_table(
    values='temperature', index=df.index.year, columns=df.index.month, aggfunc='mean'
).round(1)
sns.heatmap(pivot_temp, annot=True, fmt='.1f', cmap='coolwarm',
            cbar_kws={'label': '°C'}, ax=axes[3], linewidths=1,
            vmin=pivot_temp.values.min(), vmax=pivot_temp.values.max())
axes[3].set_title('Average Temperature by Year and Month (°C)', fontweight='bold')
axes[3].set_xlabel('Month')
axes[3].set_ylabel('Year')

plt.tight_layout()
plt.savefig('timeseries_analysis.png', dpi=150)
plt.close()
print("Multi-panel time series analysis saved as 'timeseries_analysis.png'.")

# Cleanup intermediate columns
intermediate_cols = ['temp_rolling_7d', 'ndvi_rolling_7d', 'temp_rolling_30d',
                     'temp_rolling_30d_std', 'precip_expanding_mean',
                     'temp_rolling_365d', 'ndvi_rolling_30d']
df.drop(columns=[c for c in intermediate_cols if c in df.columns], inplace=True)
df.drop(columns=['month'], inplace=True, errors='ignore')

print("\nAll time series tasks completed successfully.")
