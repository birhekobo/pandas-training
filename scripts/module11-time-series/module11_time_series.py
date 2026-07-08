"""
Module 11: Time Series Analysis in Pandas
==========================================
Demonstrates datetime parsing, date ranges, resampling, rolling statistics,
moving averages, shift, and diff operations.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any


def create_time_series() -> pd.DataFrame:
    """Create sample time series data for demonstrations."""
    np.random.seed(42)
    date_rng: pd.DatetimeIndex = pd.date_range(start="2024-01-01", end="2024-12-31", freq="D")
    df: pd.DataFrame = pd.DataFrame(
        date_rng, columns=["Date"]
    )
    df["Temperature"] = np.random.normal(25, 5, len(date_rng)).round(1)
    df["Humidity"] = np.random.uniform(40, 90, len(date_rng)).round(1)
    df["Rainfall"] = np.random.exponential(2, len(date_rng)).round(2)
    df["Sales"] = np.random.randint(100, 500, len(date_rng))
    df.set_index("Date", inplace=True)
    print(f"[INFO] Time series DataFrame created with shape: {df.shape}")
    print(f"[INFO] Date range: {df.index.min()} to {df.index.max()}")
    return df


def demonstrate_datetime_parsing() -> None:
    """Demonstrate datetime parsing from strings."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Datetime Parsing")
        print("=" * 60)

        date_strings: pd.Series = pd.Series([
            "2024-01-15", "2024/02/20", "March 5, 2024",
            "2024.04.10", "15-Jan-2024", "20240520",
        ])
        print("Original date strings:")
        print(date_strings)

        parsed: pd.Series = pd.to_datetime(date_strings, format="mixed")
        print("\nParsed datetime objects:")
        print(parsed)

        print(f"\nParsed dtype: {parsed.dtype}")

        print("[PASS] demonstrate_datetime_parsing completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_datetime_parsing: {e}")


def demonstrate_date_range() -> None:
    """Demonstrate creation of date ranges."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Date Range Creation")
        print("=" * 60)

        # Daily range
        daily: pd.DatetimeIndex = pd.date_range("2024-01-01", "2024-01-10", freq="D")
        print(f"[1] Daily range (10 days):\n{daily}\n")

        # Business days
        bday: pd.DatetimeIndex = pd.bdate_range("2024-01-01", "2024-01-15")
        print(f"[2] Business day range:\n{bday}\n")

        # Hourly
        hourly: pd.DatetimeIndex = pd.date_range("2024-01-01", periods=10, freq="h")
        print(f"[3] Hourly range (10 periods):\n{hourly}\n")

        # Monthly
        monthly: pd.DatetimeIndex = pd.date_range("2024-01-01", periods=6, freq="ME")
        print(f"[4] Monthly range (6 periods):\n{monthly}\n")

        # Custom frequency
        custom: pd.DatetimeIndex = pd.date_range("2024-01-01", periods=5, freq="2W")
        print(f"[5] Custom frequency (2-week intervals):\n{custom}\n")

        print("[PASS] demonstrate_date_range completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_date_range: {e}")


def demonstrate_resampling(df: pd.DataFrame) -> None:
    """Demonstrate resampling to different frequencies."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Resampling")
        print("=" * 60)

        # Monthly resample
        monthly: pd.DataFrame = df.resample("ME").agg({
            "Temperature": "mean",
            "Humidity": "mean",
            "Rainfall": "sum",
            "Sales": "sum",
        }).round(1)
        print("[1] Monthly resampled data (mean/sum):")
        print(monthly.head(6))

        # Quarterly resample
        quarterly: pd.DataFrame = df.resample("QE").mean().round(1)
        print("\n[2] Quarterly resampled data (mean):")
        print(quarterly)

        # Weekly resample
        weekly: pd.DataFrame = df.resample("W").agg({
            "Temperature": ["mean", "max", "min"],
            "Sales": "sum",
        })
        print(f"\n[3] Weekly resampled data:\n{weekly.head(8)}")

        print("[PASS] demonstrate_resampling completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_resampling: {e}")


def demonstrate_rolling(df: pd.DataFrame) -> None:
    """Demonstrate rolling window statistics."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Rolling Window Statistics")
        print("=" * 60)

        print("Original Temperature (first 10 days):")
        print(df["Temperature"].head(10))

        # 7-day rolling mean
        rolling_mean: pd.Series = df["Temperature"].rolling(window=7).mean()
        print("\n[1] 7-day rolling mean (first 15 days):")
        print(rolling_mean.head(15))

        # 30-day rolling std
        rolling_std: pd.Series = df["Temperature"].rolling(window=30).std()
        print(f"\n[2] 30-day rolling std (first 35 days):")
        print(rolling_std.head(35))

        # Rolling with min_periods
        rolling_min: pd.Series = df["Temperature"].rolling(window=14, min_periods=5).min()
        print(f"\n[3] 14-day rolling min (min_periods=5, first 20 days):")
        print(rolling_min.head(20))

        print("[PASS] demonstrate_rolling completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_rolling: {e}")


def demonstrate_moving_average(df: pd.DataFrame) -> None:
    """Demonstrate moving average calculations."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Moving Averages")
        print("=" * 60)

        # Simple moving average (SMA)
        sma_7: pd.Series = df["Sales"].rolling(window=7).mean()
        sma_30: pd.Series = df["Sales"].rolling(window=30).mean()

        print("[1] Sales data with 7-day and 30-day SMA (first 40 days):")
        sma_df: pd.DataFrame = pd.DataFrame({
            "Original": df["Sales"].head(40),
            "SMA_7": sma_7.head(40),
            "SMA_30": sma_30.head(40),
        })
        print(sma_df)

        # Exponentially weighted moving average (EWMA)
        ewm: pd.Series = df["Sales"].ewm(span=7, adjust=False).mean()
        print("\n[2] Exponentially weighted MA (span=7, first 20 days):")
        ewm_df: pd.DataFrame = pd.DataFrame({
            "Original": df["Sales"].head(20),
            "EWMA": ewm.head(20),
        })
        print(ewm_df)

        print("[PASS] demonstrate_moving_average completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_moving_average: {e}")


def demonstrate_shift_diff(df: pd.DataFrame) -> None:
    """Demonstrate shift() and diff() operations."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Shift and Diff Operations")
        print("=" * 60)

        print("Original Sales (first 15 days):")
        print(df["Sales"].head(15))

        # Shift forward
        shift_1: pd.Series = df["Sales"].shift(1)
        print(f"\n[1] Shift by 1 (previous day's sales, first 15):")
        print(shift_1.head(15))

        # Diff
        daily_diff: pd.Series = df["Sales"].diff()
        print(f"\n[2] Daily difference (first 15):")
        print(daily_diff.head(15))

        # Percentage change
        pct_change: pd.Series = df["Sales"].pct_change() * 100
        print(f"\n[3] Daily percentage change (%):")
        print(pct_change.head(15).round(2))

        # Shift with multi-period and fill
        shift_7: pd.Series = df["Sales"].shift(7)
        print(f"\n[4] 7-day shift (week-over-week, first 20):")
        shift_df: pd.DataFrame = pd.DataFrame({
            "Current": df["Sales"].head(20),
            "7_days_ago": shift_7.head(20),
        })
        print(shift_df)

        print("[PASS] demonstrate_shift_diff completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_shift_diff: {e}")


def main() -> None:
    """Run all time series demonstrations."""
    print("=" * 60)
    print("MODULE 11: TIME SERIES ANALYSIS")
    print("=" * 60)

    df: pd.DataFrame = create_time_series()
    print(df.head(10))

    demonstrate_datetime_parsing()
    demonstrate_date_range()
    demonstrate_resampling(df)
    demonstrate_rolling(df)
    demonstrate_moving_average(df)
    demonstrate_shift_diff(df)

    print("\n" + "=" * 60)
    print("MODULE 11 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
