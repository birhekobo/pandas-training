# Module 7 Assignment: Data Cleaning with Pandas

**Objective**: Apply a systematic data cleaning pipeline to a real-world dataset with intentional quality issues.

---

## Dataset

The file `raw_land_quality.csv` is located in the `datasets/` directory. This dataset contains synthetic land surface temperature (LST) records with deliberate quality issues:

- Missing values (`NaN`, `NA`, empty strings)
- Duplicate rows (exact and near-duplicates)
- Inconsistent string formatting (mixed case, extra whitespace)
- Wrong data types (numbers stored as strings)
- Outliers (unrealistic temperature values, negative NDVI)
- Inconsistent categorical labels

**Data columns**:
- `station_id` — string identifier for monitoring station
- `date` — date of observation (currently object/string)
- `lst_day` — daytime land surface temperature (°C)
- `lst_night` — nighttime land surface temperature (°C)
- `ndvi` — Normalized Difference Vegetation Index (theoretical range -1 to 1)
- `land_cover` — vegetation class (Forest, Grassland, Urban, Cropland, etc.)
- `elevation_m` — station elevation in meters
- `precip_mm` — monthly precipitation in mm

---

## Instructions

Write a Python script that performs the following cleaning steps in order. Print **before/after** information at each step.

### Step 1: Load and Inspect

```python
import pandas as pd
import numpy as np

import os
df = pd.read_csv(os.path.join('..', 'datasets', 'raw_land_quality.csv'))
```

- Display shape, column names, dtypes, and first 5 rows.
- Show a summary of missing values per column.
- Show basic descriptive statistics.

### Step 2: Handle Missing Values

- Identify all columns with missing values.
- For numeric columns, decide on an appropriate fill strategy (mean, median, or interpolation). Document your reasoning.
- For `land_cover`, fill missing values with the mode.
- Drop rows where `station_id` or `date` is missing (critical fields).
- Show missing value counts after cleaning.

### Step 3: Remove Duplicates

- Find and display exact duplicate rows.
- Print the count of duplicates found.
- Remove exact duplicates (keeping the first occurrence).
- **Bonus**: Identify near-duplicates where `lst_day`, `lst_night`, and `ndvi` are identical but other fields differ slightly.

### Step 4: Clean String Columns

- Strip leading/trailing whitespace from all string columns.
- Convert `station_id` to uppercase.
- Standardize `land_cover` labels: title case, then map variations to canonical forms:
  - "Forest", "forest", "FOREST", "Forest " → "Forest"
  - "Grassland", "grass land", "grassland", "Grass" → "Grassland"
  - "Urban", "urban ", "urban area" → "Urban"
  - "Cropland", "cropland", "crop land", "Agriculture" → "Cropland"
- Verify the cleaned unique values in `land_cover`.

### Step 5: Convert Data Types

- Convert `date` to datetime with `pd.to_datetime()`.
- Convert `lst_day`, `lst_night`, `ndvi`, and `precip_mm` to numeric, coercing errors to NaN.
- Convert `station_id` to categorical.
- Verify dtypes after conversion.

### Step 6: Detect and Handle Outliers

Define outlier detection rules and apply them:

- `lst_day` or `lst_night`: values below -50°C or above 60°C.
- `ndvi`: values outside [-0.1, 1.0] (NDVI > 1 or < -0.1 is unlikely for vegetated surfaces).
- `precip_mm`: values below 0 or above 2000 (monthly).

For each:
- Count and display the outliers found.
- Replace outliers with `NaN` and explain why (rather than removing).
- **Optional**: Replace with the column median or use Winsorization.

### Step 7: Document the Cleaning Pipeline

Create a summary dictionary or DataFrame that tracks:

| Step | Action | Rows Before | Rows After | Columns Affected |
|------|--------|-------------|------------|------------------|
| 2    | Fill missing | X | Y | col1, col2 |
| 3    | Drop duplicates | X | Y | — |
| ...  | ... | ... | ... | ... |

### Step 8: Save Cleaned Dataset

Save the cleaned DataFrame as `cleaned_land_quality.csv` with:
- No index column.
- UTF-8 encoding.
- Commit the file to your repository.

---

## Submission Guidelines

1. Submit a single Python script `assignment_module07.py`.
2. Run the script end-to-end and capture the console output/log.
3. Submit both the script and the generated `cleaned_land_quality.csv`.
4. Include a brief report (in comments at the top of your script or in a markdown section) describing:
   - The most challenging data quality issue you encountered.
   - The rationale for your outlier handling strategy.
   - How you verified the integrity of the cleaned dataset.
5. Deadline: As specified by your instructor.
