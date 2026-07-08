// ============================================================
// Chapter 11 — Time Series
// ============================================================

#import "../common.typ": *

= Time Series

Time-series analysis is one of pandas' killer features. With first-class support for date/time indexes, resampling, and rolling windows, pandas makes working with temporal data straightforward.

== Date/Time Data Types

Pandas uses two main types for temporal data:

- #ic("Timestamp") — a single point in time
- #ic("DatetimeIndex") — an index of timestamps
- #ic("Timedelta") — a duration
- #ic("Period") — a time span (e.g., a month)

== Creating Date/Time Objects

=== Timestamps

#codeblock[
```python
import pandas as pd
import numpy as np

# From string
ts = pd.Timestamp("2026-07-08")
print(ts)                   # 2026-07-08 00:00:00

# From components
ts = pd.Timestamp(year=2026, month=7, day=8, hour=14)

# Now
ts = pd.Timestamp.now()
print(ts)
```
]

=== DatetimeIndex

#codeblock[
```python
# Using pd.to_datetime()
dates = pd.to_datetime(["2026-01-01", "2026-01-05", "2026-01-10"])
print(dates)
# DatetimeIndex(['2026-01-01', '2026-01-05', '2026-01-10'], dtype='datetime64[ns]', freq=None)

# Date range
dates = pd.date_range(start="2026-01-01", end="2026-12-31", freq="D")
print(len(dates))  # 365

# Date range with periods
dates = pd.date_range(start="2026-01-01", periods=100, freq="D")

# Business days only
dates = pd.bdate_range(start="2026-01-01", end="2026-12-31")
```
]

=== Timedelta

#codeblock[
```python
# Duration
td = pd.Timedelta(days=7, hours=3)
print(td)  # 7 days 03:00:00

# From string
td = pd.Timedelta("7 days 3 hours")

# Arithmetic
print(pd.Timestamp("2026-07-08") + pd.Timedelta("10 days"))
print(pd.Timestamp("2026-07-08") - pd.Timedelta("5 days"))
```
]

=== Period (Time Span)

#codeblock[
```python
# Monthly period
p = pd.Period("2026-07", freq="M")
print(p)  # 2026-07

# Period range
pr = pd.period_range(start="2026-01", periods=12, freq="M")
print(pr)
# PeriodIndex(['2026-01', '2026-02', ..., '2026-12'], dtype='period[M]', freq='M')
```
]

#tip[Use #ic("Period") for calendar-aware time spans (months, quarters, years). Use #ic("DatetimeIndex") for exact timestamps.]

== Setting a DatetimeIndex

#codeblock[
```python
# Parse dates when reading
df = pd.read_csv("sales.csv", parse_dates=["date"], index_col="date")

# Or set after reading
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date")

# Sort the index (required for many operations)
df = df.sort_index()
```
]

== Indexing and Slicing

#codeblock[
```python
# Select a specific date
df.loc["2026-07-08"]

# Select a range (inclusive of both ends)
df.loc["2026-01":"2026-03"]        # first quarter

# Partial string indexing
df.loc["2026"]                     # all of 2026
df.loc["2026-07"]                  # July 2026

# Before / after a date
df.loc[:"2026-06-30"]              # first half
df.loc["2026-07-01":]              # second half
```
]

== Resampling

Resampling changes the frequency of the time series:

=== Downsampling (higher freq → lower freq)

#codeblock[
```python
# Daily to monthly — sum
monthly = df.resample("ME").sum()

# Daily to weekly — mean
weekly = df.resample("W").mean()

# Daily to quarterly — sum with label at end
quarterly = df.resample("QE").sum()

# Daily to yearly
yearly = df.resample("YE").sum()

# Custom aggregation per resample group
result = df.resample("ME").agg({
    "revenue": "sum",
    "orders": "count",
    "avg_price": "mean",
})
```
]

=== Upsampling (lower freq → higher freq)

#codeblock[
```python
# Monthly to daily — forward fill
daily = monthly.resample("D").ffill()

# Monthly to daily — linear interpolation
daily = monthly.resample("D").interpolate(method="linear")
```
]

#warning[When upsampling, you _must_ specify how to fill the introduced NaN values. #ic("ffill()") copies the last observation; #ic("bfill()") uses the next one; #ic("interpolate()") performs interpolation.]

=== Resample Offset Aliases

| Alias | Description |
|---|---|
| #ic("D") | Calendar day |
| #ic("B") | Business day |
| #ic("W") | Weekly (Sunday) |
| #ic("W-MON") | Weekly (Monday) |
| #ic("MS") | Month start |
| #ic("ME") | Month end |
| #ic("QS") | Quarter start |
| #ic("QE") | Quarter end |
| #ic("YS") | Year start |
| #ic("YE") | Year end |
| #ic("h") | Hourly |
| #ic("T") or #ic("min") | Minutely |
| #ic("S") | Secondly |

== Shifting and Lagging

#codeblock[
```python
# Shift values forward (lag)
df["revenue_lag1"] = df["revenue"].shift(1)       # previous day
df["revenue_lag7"] = df["revenue"].shift(7)       # same day last week

# Shift values backward (lead)
df["revenue_lead1"] = df["revenue"].shift(-1)     # next day

# Percent change
df["revenue_pct_change"] = df["revenue"].pct_change()
df["revenue_pct_change_7d"] = df["revenue"].pct_change(periods=7)

# Difference
df["revenue_diff"] = df["revenue"].diff()          # daily change
df["revenue_diff_7d"] = df["revenue"].diff(7)      # week-over-week change
```
]

== Rolling Windows

#codeblock[
```python
# 7-day rolling mean
df["revenue_sma7"] = df["revenue"].rolling(window=7).mean()

# 30-day rolling mean with min_periods
df["revenue_sma30"] = df["revenue"].rolling(window=30, min_periods=10).mean()

# Multiple rolling statistics
df["rolling_std"] = df["revenue"].rolling(7).std()
df["rolling_max"] = df["revenue"].rolling(7).max()
df["rolling_min"] = df["revenue"].rolling(7).min()

# Rolling with custom function
df["rolling_range"] = df["revenue"].rolling(7).apply(
    lambda x: x.max() - x.min(), raw=True
)
```
]

== Expanding Windows

#codeblock[
```python
# Cumulative sum
df["cumulative_revenue"] = df["revenue"].expanding().sum()

# Cumulative mean
df["cumulative_avg_revenue"] = df["revenue"].expanding().mean()

# Cumulative max
df["cumulative_max"] = df["revenue"].expanding().max()
```
]

== Exponential Weighted Windows

#codeblock[
```python
# EWMA
df["ewma_7"] = df["revenue"].ewm(span=7, adjust=False).mean()
df["ewma_30"] = df["revenue"].ewm(span=30, adjust=False).mean()

# EWM standard deviation
df["ewm_std"] = df["revenue"].ewm(span=7).std()
```
]

== Time Zone Handling

#codeblock[
```python
# Localize (assign timezone to naive timestamps)
df.index = df.index.tz_localize("UTC")

# Convert to another timezone
df_london = df.tz_convert("Europe/London")
df_ny = df.tz_convert("US/Eastern")

# Remove timezone
df = df.tz_localize(None)
```
]

== Date/Time Component Extraction

#codeblock[
```python
df["year"] = df.index.year
df["month"] = df.index.month
df["day"] = df.index.day
df["dayofweek"] = df.index.dayofweek       # Monday=0
df["dayofyear"] = df.index.dayofyear
df["quarter"] = df.index.quarter
df["is_month_start"] = df.index.is_month_start
df["is_month_end"] = df.index.is_month_end
df["is_weekend"] = df.index.weekday >= 5
```
]

== Real-World Example

#codeblock[
```python
df = (
    pd.read_csv("daily_sales.csv", parse_dates=["date"])
    .set_index("date")
    .sort_index()
    .assign(
        revenue_7d_sma=lambda x: x["revenue"].rolling(7).mean(),
        revenue_30d_sma=lambda x: x["revenue"].rolling(30).mean(),
        revenue_lag7=lambda x: x["revenue"].shift(7),
        revenue_pct_change=lambda x: x["revenue"].pct_change(),
        month=lambda x: x.index.month,
        dayofweek=lambda x: x.index.dayofweek,
    )
    .query("index >= '2025-01-01'")
)

# Monthly aggregation
monthly = df.resample("ME").agg(
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
    num_days=("revenue", "count"),
    std_revenue=("revenue", "std"),
)
print(monthly)
```
]

== Summary

| Operation | Function |
|---|---|
| Create date range | #ic("pd.date_range()") |
| Parse dates | #ic("pd.to_datetime()") |
| Set index | #ic("df.set_index()") |
| Change frequency | #ic("df.resample()") |
| Shift / lag | #ic("df.shift()") |
| Percent change | #ic("df.pct_change()") |
| Rolling window | #ic("df.rolling()") |
| Expanding window | #ic("df.expanding()") |
| EWMA | #ic("df.ewm()") |

== Exercises

1. Generate a daily date range for the year 2026. Create a random walk series and plot it.
2. Load a dataset with a date column, set it as the index, and resample to monthly frequency.
3. Compute the 7-day rolling mean and standard deviation of a time series.
4. Create a year-over-year comparison by using #ic("shift(365)") to compare each day with the same day last year.
5. Extract the day-of-week and month from a datetime index and analyse weekly and monthly patterns.
6. Build a simple trading strategy: calculate a 20-day vs 50-day moving average crossover and generate buy/sell signals.
