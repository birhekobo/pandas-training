# Module 11 Assignment: Time Series Analysis with Pandas

**Objective**: Work with time-indexed data covering resampling, rolling statistics, seasonal decomposition, and visualization.

---

## Dataset: `climate_ndvi_timeseries.csv`

The file `climate_ndvi_timeseries.csv` is located in the `datasets/` directory. It contains daily environmental observations:

| Column | Description |
|--------|-------------|
| `date` | Observation date |
| `station_id` | Monitoring station code |
| `temperature` | Daily mean temperature (°C) |
| `precipitation` | Daily precipitation (mm) |
| `ndvi` | Normalized Difference Vegetation Index |
| `lst_day` | Daytime land surface temperature (°C) |
| `lst_night` | Nighttime land surface temperature (°C) |
| `soil_moisture` | Soil moisture (%) |

The data spans January 2015 – December 2024 for three stations in different climate zones.

---

## Tasks

### Task 1: Load and Prepare the Data

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

import os
df = pd.read_csv(os.path.join('..', 'datasets', 'climate_ndvi_timeseries.csv'))
```

1. Parse `date` as datetime and set it as the index.
2. Sort the index chronologically.
3. Check for missing dates and gaps in the time index.
4. Handle missing values: forward-fill for up to 3 consecutive days, then use linear interpolation for larger gaps.
5. Display basic info and the first/last rows.

---

### Task 2: Resample to Monthly and Yearly

1. **Monthly resample**: Calculate monthly means for all numeric columns.
2. **Yearly resample**: Calculate yearly totals for `precipitation` and yearly means for other columns.
3. Create a subplot figure showing:
   - Original daily temperature (first year only, for clarity)
   - Monthly mean temperature
   - Yearly mean temperature
4. Show the number of observations per year to verify data completeness.

**Starter code:**
```python
# Monthly resample
monthly = df.resample('M').mean()

# Yearly resample
yearly = df.resample('Y').agg({'temperature': 'mean', 'precipitation': 'sum', ...})

# Subplot comparison
fig, axes = plt.subplots(3, 1, figsize=(12, 8))
```

---

### Task 3: Rolling Statistics

1. Calculate a **7-day rolling mean** for `temperature` and `ndvi`.
2. Calculate a **30-day rolling mean** and **30-day rolling standard deviation** for `temperature`.
3. Overlay the rolling means on a plot of the original daily data for the year 2020.
4. Calculate an **expanding (cumulative) mean** for `precipitation`.
5. Identify dates where `temperature` deviates more than 2 rolling standard deviations from the 30-day rolling mean (anomaly detection).

```python
# 7-day rolling
df['temp_rolling_7d'] = df['temperature'].rolling(window=7).mean()

# 30-day rolling with std
df['temp_rolling_30d'] = df['temperature'].rolling(30).mean()
df['temp_rolling_30d_std'] = df['temperature'].rolling(30).std()

# Anomaly detection
anomalies = df[abs(df['temperature'] - df['temp_rolling_30d']) > 2 * df['temp_rolling_30d_std']]
```

---

### Task 4: Seasonal Pattern Analysis

1. Decompose the `temperature` time series into trend, seasonal, and residual components using `seasonal_decompose` (assume annual period of 365 days).
2. Plot the decomposition components.
3. Group by month and calculate the **average monthly temperature** across all years.
4. Create a **boxplot by month** to visualize the distribution of temperatures within each month.
5. Identify the warmest and coldest months on average.

```python
# Seasonal decomposition
decomposition = seasonal_decompose(df['temperature'].dropna(), model='additive', period=365)
decomposition.plot()

# Average monthly temperature
df['month'] = df.index.month
monthly_avg = df.groupby('month')['temperature'].mean()
```

---

### Task 5: Multi-Station Comparison

If the dataset contains multiple stations:

1. Group by `station_id` and year — calculate annual mean temperature and total precipitation for each station.
2. Create a bar chart comparing annual precipitation across stations.
3. Create a line plot comparing monthly NDVI across stations (one line per station).
4. Calculate the correlation matrix between stations for monthly temperature.

```python
# Annual comparison by station
annual_station = df.groupby([df.index.year, 'station_id']).agg(...)

# Monthly NDVI by station
monthly_ndvi = df.groupby([df['station_id'], df.index.month])['ndvi'].mean().unstack(0)
```

---

### Task 6: Time Series Visualization Portfolio

Create a **single multi-panel figure** (or several high-quality figures) that tells a story about the climate data:

1. Panel 1: Full 10-year temperature time series with 365-day rolling mean overlay.
2. Panel 2: Monthly precipitation as a bar chart (color by season).
3. Panel 3: NDVI time series with anomalies highlighted (points where NDVI < 0.1 or > 0.9 flagged).
4. Panel 4: Heatmap of average temperature by year and month (years as rows, months as columns).
5. Save the figure as `timeseries_analysis.png`.

```python
fig, axes = plt.subplots(4, 1, figsize=(14, 16))

# Panel 1: Temperature with rolling mean
axes[0].plot(df.index, df['temperature'], ...)

# Panel 2: Monthly precipitation

# Panel 3: NDVI with anomalies

# Panel 4: Year-Month temperature heatmap

plt.tight_layout()
plt.savefig('timeseries_analysis.png', dpi=150)

# Optional: Year-Month heatmap
pivot_temp = df.pivot_table(values='temperature', index=df.index.year, columns=df.index.month)
sns.heatmap(pivot_temp, annot=True, fmt='.1f', cmap='coolwarm', ax=axes[3])
```

---

## Submission Guidelines

1. Submit a single Python script `assignment_module11.py`.
2. Submit all generated figures as PNG files.
3. Ensure all resampled and rolling results are printed with descriptions.
4. Document any data quality issues found and how they were handled.
5. Include a brief interpretation of the seasonal patterns observed.
6. Deadline: As specified by your instructor.
