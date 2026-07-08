"""
Module 14 Solution: Real-World Pandas Project
----------------------------------------------
Project Option A: Global Climate Trend Analysis
Analyze multi-decade global temperature anomalies.

Data source: Simulated climate data based on real-world trends.
"""

from typing import Optional
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 120


def load_and_prepare_data(filepath: str) -> pd.DataFrame:
    """Load global temperature data and prepare for analysis."""
    df = pd.read_csv(filepath, parse_dates=['date'])
    df = df.set_index('date').sort_index()
    df['year'] = df.index.year
    df['decade'] = (df['year'] // 10) * 10
    df['month'] = df.index.month
    return df


def compute_global_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Compute annual and decadal temperature trends."""
    annual = df.groupby('year').agg(
        global_temp=('temperature_anomaly', 'mean'),
        temp_std=('temperature_anomaly', 'std')
    ).round(3)

    # Linear regression for trend
    slope, intercept, r_value, p_value, std_err = stats.linregress(
        annual.index, annual['global_temp']
    )
    annual['trend'] = intercept + slope * annual.index
    annual['trend_line'] = slope * annual.index + intercept

    print(f"Global warming trend: {slope:.4f} °C/year ({slope * 100:.2f} °C/century)")
    print(f"R² = {r_value ** 2:.3f}, p = {p_value:.2e}")

    decadal = df.groupby(['continent', 'decade']).agg(
        mean_temp=('temperature_anomaly', 'mean'),
        max_temp=('temperature_anomaly', 'max')
    ).round(3)

    return annual, decadal


def create_visualizations(df: pd.DataFrame, annual: pd.DataFrame,
                          decadal: pd.DataFrame, output_dir: str = '.') -> None:
    """Generate all project visualizations."""

    # 1. Global Temperature Anomaly Time Series with Trend
    fig1, ax1 = plt.subplots(figsize=(14, 6))
    ax1.fill_between(annual.index,
                     annual['global_temp'] - annual['temp_std'],
                     annual['global_temp'] + annual['temp_std'],
                     alpha=0.2, color='steelblue', label='±1σ')
    ax1.plot(annual.index, annual['global_temp'], color='steelblue',
             linewidth=1.5, marker='o', markersize=3, label='Annual Anomaly')
    ax1.plot(annual.index, annual['trend_line'], color='red',
             linewidth=2, linestyle='--', label='Linear Trend')
    ax1.axhline(y=0, color='black', linewidth=0.5, linestyle='-')
    ax1.set_title('Global Temperature Anomaly with Linear Trend',
                  fontsize=14, fontweight='bold')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Temperature Anomaly (°C)')
    ax1.legend()
    ax1.text(0.02, 0.95,
             f"Trend: {annual['trend_line'].iloc[-1] - annual['trend_line'].iloc[0]:.2f}°C total",
             transform=ax1.transAxes, fontsize=10, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    plt.tight_layout()
    plt.savefig(f'{output_dir}/global_temperature_trend.png', dpi=150)
    plt.close()
    print(f"1. Saved: {output_dir}/global_temperature_trend.png")

    # 2. Heatmap: Temperature Anomalies by Year and Continent
    heatmap_data = decadal['mean_temp'].unstack(level=0)
    fig2, ax2 = plt.subplots(figsize=(12, 8))
    sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='RdBu_r',
                center=0, linewidths=0.5, cbar_kws={'label': '°C'},
                ax=ax2, vmin=-1.5, vmax=1.5)
    ax2.set_title('Temperature Anomalies by Decade and Continent (°C)',
                  fontsize=14, fontweight='bold')
    ax2.set_xlabel('Continent')
    ax2.set_ylabel('Decade')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/decade_continent_heatmap.png', dpi=150)
    plt.close()
    print(f"2. Saved: {output_dir}/decade_continent_heatmap.png")

    # 3. Bar Chart: Warming Rates Across Continents
    continent_warming = {}
    for continent in df['continent'].unique():
        cdata = df[df['continent'] == continent]
        cyearly = cdata.groupby('year')['temperature_anomaly'].mean()
        slope, _, _, _, _ = stats.linregress(cyearly.index, cyearly.values)
        continent_warming[continent] = slope

    warming_rates = pd.Series(continent_warming).sort_values()
    colors = ['red' if v > 0 else 'blue' for v in warming_rates.values]

    fig3, ax3 = plt.subplots(figsize=(10, 6))
    bars = ax3.barh(warming_rates.index, warming_rates.values * 100,
                    color=colors, edgecolor='black', alpha=0.7)
    ax3.axvline(x=0, color='black', linewidth=0.8)
    ax3.set_title('Warming Rate by Continent (°C per Century)',
                  fontsize=14, fontweight='bold')
    ax3.set_xlabel('Temperature Change (°C / 100 years)')
    for bar, val in zip(bars, warming_rates.values * 100):
        ax3.text(val + 0.01 if val > 0 else val - 0.05,
                 bar.get_y() + bar.get_height() / 2,
                 f'{val:.2f}°C', va='center',
                 fontsize=10, fontweight='bold')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/warming_rates_by_continent.png', dpi=150)
    plt.close()
    print(f"3. Saved: {output_dir}/warming_rates_by_continent.png")

    print("\nAll visualizations created successfully.")


if __name__ == '__main__':
    print("=" * 70)
    print("MODULE 14 PROJECT: GLOBAL CLIMATE TREND ANALYSIS")
    print("=" * 70)

    import os
    data_path = os.path.join('..', 'datasets', 'global_climate_data.csv')
    df = load_and_prepare_data(data_path)
    print(f"\nData shape: {df.shape}")
    print(f"Date range: {df.index.min().year} – {df.index.max().year}")
    print(f"Continents: {df['continent'].unique()}")
    print(f"Countries: {df['country'].nunique()}")

    annual, decadal = compute_global_trends(df)
    create_visualizations(df, annual, decadal)

    print("\n" + "=" * 70)
    print("PROJECT COMPLETED SUCCESSFULLY")
    print("=" * 70)
