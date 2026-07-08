"""
Module 7 Solution: Data Cleaning with Pandas
---------------------------------------------
Complete data cleaning pipeline for raw land surface temperature data.
"""

from typing import Dict, Any
import pandas as pd
import numpy as np

# ===========================================================================
# STEP 1: Load and Inspect
# ===========================================================================
print("=" * 70)
print("STEP 1: LOAD AND INSPECT")
print("=" * 70)

import os
dataset_path = os.path.join('..', 'datasets', 'raw_land_quality.csv')
df = pd.read_csv(dataset_path)

print(f"Shape: {df.shape}")
print(f"\nColumn names: {list(df.columns)}")
print(f"\nData types:\n{df.dtypes}")
print(f"\nFirst 5 rows:\n{df.head()}")
print(f"\nMissing values per column:\n{df.isnull().sum()}")
print(f"\nDescriptive statistics:\n{df.describe(include='all')}")

cleaning_log: list[Dict[str, Any]] = []
rows_before = len(df)

# ===========================================================================
# STEP 2: Handle Missing Values
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 2: HANDLE MISSING VALUES")
print("=" * 70)

print(f"\nMissing values before:\n{df.isnull().sum()}")
print(f"\nPercentage missing:\n{df.isnull().mean() * 100}")

# Drop rows where critical fields are missing
critical_mask = df['station_id'].isna() | df['date'].isna()
print(f"\nDropping {critical_mask.sum()} rows with missing station_id or date.")
df = df[~critical_mask].copy()

# Fill numeric columns: use median for robustness against outliers
numeric_cols = ['lst_day', 'lst_night', 'ndvi', 'elevation_m', 'precip_mm']
for col in numeric_cols:
    if col in df.columns:
        median_val = df[col].median()
        n_missing = df[col].isna().sum()
        if n_missing > 0:
            df[col] = df[col].fillna(median_val)
            print(f"Filled {n_missing} missing values in '{col}' with median ({median_val:.2f}).")

# Fill land_cover with mode
if 'land_cover' in df.columns:
    mode_val = df['land_cover'].mode().iloc[0] if not df['land_cover'].mode().empty else 'Unknown'
    n_missing_lc = df['land_cover'].isna().sum()
    if n_missing_lc > 0:
        df['land_cover'] = df['land_cover'].fillna(mode_val)
        print(f"Filled {n_missing_lc} missing values in 'land_cover' with mode ('{mode_val}').")

rows_after_step2 = len(df)
cleaning_log.append({
    'step': 2,
    'action': 'Handle missing values',
    'rows_before': rows_before,
    'rows_after': rows_after_step2,
    'columns_affected': ['station_id', 'date', 'lst_day', 'lst_night', 'ndvi', 'elevation_m', 'precip_mm', 'land_cover']
})

print(f"\nMissing values after cleaning:\n{df.isnull().sum()}")

# ===========================================================================
# STEP 3: Remove Duplicates
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 3: REMOVE DUPLICATES")
print("=" * 70)

# Find exact duplicates
exact_dupes = df[df.duplicated(keep=False)]
print(f"Exact duplicate rows (including first occurrence): {len(exact_dupes)}")
if not exact_dupes.empty:
    print(f"Duplicates found:\n{exact_dupes.head(10)}")

n_before_dedup = len(df)
df = df.drop_duplicates(keep='first')
n_removed = n_before_dedup - len(df)
print(f"Removed {n_removed} exact duplicate rows.")

# Bonus: Find near-duplicates on key numeric columns
key_cols = ['lst_day', 'lst_night', 'ndvi']
near_dupes = df[df.duplicated(subset=key_cols, keep=False)]
if not near_dupes.empty:
    n_near = len(near_dupes)
    print(f"Found {n_near} near-duplicate rows (same LST and NDVI values).")

cleaning_log.append({
    'step': 3,
    'action': 'Remove duplicates',
    'rows_before': n_before_dedup,
    'rows_after': len(df),
    'columns_affected': ['all']
})

# ===========================================================================
# STEP 4: Clean String Columns
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 4: CLEAN STRING COLUMNS")
print("=" * 70)

# Strip whitespace from all object columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

# Convert station_id to uppercase
df['station_id'] = df['station_id'].str.upper()
print("Converted 'station_id' to uppercase.")

# Standardize land_cover
land_cover_mapping: dict[str, str] = {
    'forest': 'Forest',
    'forest ': 'Forest',
    'FOREST': 'Forest',
    'grass land': 'Grassland',
    'grassland': 'Grassland',
    'Grass': 'Grassland',
    'urban ': 'Urban',
    'urban area': 'Urban',
    'cropland': 'Cropland',
    'crop land': 'Cropland',
    'Agriculture': 'Cropland',
}

if 'land_cover' in df.columns:
    df['land_cover'] = df['land_cover'].str.title()
    df['land_cover'] = df['land_cover'].replace(land_cover_mapping)
    # Also apply mapping to lower-cased version for any misses
    df['land_cover'] = df['land_cover'].str.lower().map(
        lambda x: land_cover_mapping.get(x, x.title())
    )

    print(f"Unique land_cover values after cleaning: {df['land_cover'].unique()}")

cleaning_log.append({
    'step': 4,
    'action': 'Clean string columns',
    'rows_before': len(df),
    'rows_after': len(df),
    'columns_affected': ['station_id', 'land_cover']
})

# ===========================================================================
# STEP 5: Convert Data Types
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 5: CONVERT DATA TYPES")
print("=" * 70)

# Convert date to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')
n_date_errors = df['date'].isna().sum()
if n_date_errors > 0:
    print(f"Warning: {n_date_errors} dates could not be parsed and were set to NaT.")

# Convert numeric columns (coerce errors to NaN)
convert_cols = ['lst_day', 'lst_night', 'ndvi', 'precip_mm', 'elevation_m']
for col in convert_cols:
    if col in df.columns:
        before = df[col].dtype
        df[col] = pd.to_numeric(df[col], errors='coerce')
        after = df[col].dtype
        n_coerced = df[col].isna().sum()
        if before != after:
            print(f"Converted '{col}' from {before} to {after}."
                  f" {n_coerced} values coerced to NaN.")

# Convert station_id to categorical
df['station_id'] = df['station_id'].astype('category')
print(f"Converted 'station_id' to categorical ({df['station_id'].nunique()} categories).")

print(f"\nFinal data types:\n{df.dtypes}")

cleaning_log.append({
    'step': 5,
    'action': 'Convert data types',
    'rows_before': len(df),
    'rows_after': len(df),
    'columns_affected': ['date', 'lst_day', 'lst_night', 'ndvi', 'precip_mm', 'elevation_m', 'station_id']
})

# ===========================================================================
# STEP 6: Detect and Handle Outliers
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 6: DETECT AND HANDLE OUTLIERS")
print("=" * 70)

outlier_counts: dict[str, int] = {}

# LST outliers: below -50 or above 60
for col in ['lst_day', 'lst_night']:
    if col in df.columns:
        mask = (df[col] < -50) | (df[col] > 60)
        n_outliers = mask.sum()
        outlier_counts[col] = n_outliers
        if n_outliers > 0:
            print(f"Found {n_outliers} outliers in '{col}' (values outside [-50, 60]). Replacing with NaN.")
            df.loc[mask, col] = np.nan

# NDVI outliers: outside [-0.1, 1.0]
if 'ndvi' in df.columns:
    mask = (df['ndvi'] < -0.1) | (df['ndvi'] > 1.0)
    n_outliers = mask.sum()
    outlier_counts['ndvi'] = n_outliers
    if n_outliers > 0:
        print(f"Found {n_outliers} outliers in 'ndvi' (values outside [-0.1, 1.0]). Replacing with NaN.")
        df.loc[mask, 'ndvi'] = np.nan

# Precipitation outliers: below 0 or above 2000
if 'precip_mm' in df.columns:
    mask = (df['precip_mm'] < 0) | (df['precip_mm'] > 2000)
    n_outliers = mask.sum()
    outlier_counts['precip_mm'] = n_outliers
    if n_outliers > 0:
        print(f"Found {n_outliers} outliers in 'precip_mm' (values outside [0, 2000]). Replacing with NaN.")
        df.loc[mask, 'precip_mm'] = np.nan

total_outliers = sum(outlier_counts.values())
print(f"\nTotal outliers handled: {total_outliers}")

# Refill the newly created NaN values from outlier removal
for col in numeric_cols:
    if col in df.columns and df[col].isna().sum() > 0:
        n_before_refill = df[col].isna().sum()
        df[col] = df[col].fillna(df[col].median())
        print(f"Refilled {n_before_refill} NaN values in '{col}' with median after outlier handling.")

cleaning_log.append({
    'step': 6,
    'action': 'Handle outliers',
    'rows_before': len(df),
    'rows_after': len(df),
    'columns_affected': list(outlier_counts.keys())
})

# ===========================================================================
# STEP 7: Document the Cleaning Pipeline
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 7: CLEANING PIPELINE SUMMARY")
print("=" * 70)

summary = pd.DataFrame(cleaning_log)
print(summary.to_string(index=False))

# ===========================================================================
# STEP 8: Save Cleaned Dataset
# ===========================================================================
print("\n" + "=" * 70)
print("STEP 8: SAVE CLEANED DATASET")
print("=" * 70)

output_file = 'cleaned_land_quality.csv'
df.to_csv(output_file, index=False, encoding='utf-8')
print(f"Cleaned dataset saved to '{output_file}'.")
print(f"Final shape: {df.shape}")
print(f"Final columns: {list(df.columns)}")
print(f"Final missing values:\n{df.isnull().sum().sum()} total remaining.")

print("\nData cleaning pipeline completed successfully.")
