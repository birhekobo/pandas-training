"""Module 07: Data Cleaning with Pandas.

Demonstrates common data cleaning tasks: handling missing values,
duplicates, string cleaning, column renaming, value replacement,
type conversion, and outlier removal using IQR and Z-score methods.
"""

import sys
import numpy as np
import pandas as pd
from typing import Any, NoReturn


def create_dirty_dataset() -> pd.DataFrame:
    """Create a intentionally messy DataFrame for cleaning demos."""
    rng = np.random.default_rng(seed=42)

    df: pd.DataFrame = pd.DataFrame({
        "Name": [
            "  Alice  ", "BOB", "charlie", "  DAViD  ", "EVE",
            None, "  FRANK ", "Grace", None, "  HENRY  ",
        ],
        "Age": [
            25, -5, 35, 150, 28,
            30, None, 200, 22, 33,
        ],
        "Salary": [
            50000, 60000, None, 75000, 52000,
            48000, 81000, -1000, None, 65000,
        ],
        "Department": [
            "Engineering", "engineering", "ENGINEERING", "Marketing",
            "Sales", "sales", "  Sales  ", "HR", "hr", "  Hr  ",
        ],
        "Join_Date": [
            "2020-01-15", "15/03/2019", "2021/07/01", None,
            "2022-12-01", "01-01-2020", "2023-06-15", "2024-01-10",
            None, "2022-09-20",
        ],
        "Rating": [
            4.5, 3.0, 5.0, 2.0, 1.0,
            4.0, -1.0, 6.0, 3.5, 4.8,
        ],
    })

    df.loc[[0, 3, 5]] = df.loc[[0, 3, 5]]
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate handling of missing values."""
    print("=" * 60)
    print("Handling Missing Values")
    print("=" * 60)
    print("Before - Missing counts:")
    print(df.isna().sum())
    print()

    df_clean: pd.DataFrame = df.copy()

    df_clean["Age"] = df_clean["Age"].fillna(df_clean["Age"].median())

    df_clean["Salary"] = df_clean["Salary"].fillna(df_clean["Salary"].median())

    df_clean["Name"] = df_clean["Name"].fillna("Unknown")

    df_clean["Join_Date"] = df_clean["Join_Date"].fillna("1900-01-01")

    print("After - Missing counts:")
    print(df_clean.isna().sum())
    print(f"Total remaining nulls: {df_clean.isna().sum().sum()}")
    print()
    return df_clean


def handle_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate duplicate detection and removal."""
    print("=" * 60)
    print("Handling Duplicates")
    print("=" * 60)
    df_dup: pd.DataFrame = pd.concat([df, df.iloc[[0, 2]]], ignore_index=True)
    print(f"Shape before: {df_dup.shape}")
    print(f"Duplicate rows: {df_dup.duplicated().sum()}")
    print("Duplicated rows:")
    print(df_dup[df_dup.duplicated(keep=False)])
    print()

    df_clean: pd.DataFrame = df_dup.drop_duplicates(keep="first")
    print(f"Shape after drop_duplicates: {df_clean.shape}")
    print()
    return df_clean


def clean_strings(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate string cleaning and normalisation."""
    print("=" * 60)
    print("String Cleaning")
    print("=" * 60)
    print("Before - Name column:")
    print(df["Name"].tolist())
    print("Before - Department column:")
    print(df["Department"].tolist())
    print()

    df_clean: pd.DataFrame = df.copy()

    df_clean["Name"] = (
        df_clean["Name"]
        .str.strip()
        .str.title()
        .fillna("Unknown")
    )

    dept_map: dict[str, str] = {
        "engineering": "Engineering",
        "sales": "Sales",
        "hr": "HR",
        "marketing": "Marketing",
    }
    df_clean["Department"] = (
        df_clean["Department"]
        .str.strip()
        .str.lower()
        .map(dept_map)
        .fillna("Other")
    )

    print("After - Name column:")
    print(df_clean["Name"].tolist())
    print("After - Department column:")
    print(df_clean["Department"].tolist())
    print()
    return df_clean


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate column renaming."""
    print("=" * 60)
    print("Renaming Columns")
    print("=" * 60)
    print("Original columns:")
    print(list(df.columns))
    print()

    df_clean: pd.DataFrame = df.rename(columns={
        "Name": "Full_Name",
        "Join_Date": "Start_Date",
        "Rating": "Performance_Rating",
    })
    print("Renamed columns:")
    print(list(df_clean.columns))
    print()

    df_clean.columns = [c.lower() for c in df_clean.columns]
    print("Lowercased columns:")
    print(list(df_clean.columns))
    print()
    return df_clean


def replace_values(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate value replacement in a DataFrame."""
    print("=" * 60)
    print("Replacing Values")
    print("=" * 60)
    print("Before - Salary column sample:")
    print(df["Salary"].tolist())
    print("Before - Rating column:")
    print(df["Rating"].tolist())
    print()

    df_clean: pd.DataFrame = df.copy()

    neg_salary_mask: pd.Series = df_clean["Salary"] < 0
    df_clean.loc[neg_salary_mask, "Salary"] = df_clean["Salary"].median()
    print(f"  Replaced {neg_salary_mask.sum()} negative salaries with median")

    df_clean["Rating"] = df_clean["Rating"].clip(lower=1.0, upper=5.0)
    print("  Clipped Rating to [1.0, 5.0]")

    df_clean["Department"] = df_clean["Department"].replace({
        "engineering": "Engineering",
        "sales": "Sales",
        "hr": "HR",
        "  Sales  ": "Sales",
        "  Hr  ": "HR",
    })

    print("After - Salary column sample:")
    print(df_clean["Salary"].tolist())
    print("After - Rating column:")
    print(df_clean["Rating"].tolist())
    print()
    return df_clean


def convert_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Demonstrate data type conversion."""
    print("=" * 60)
    print("Data Type Conversion")
    print("=" * 60)
    print("Before dtypes:")
    print(df.dtypes)
    print()

    df_clean: pd.DataFrame = df.copy()

    df_clean["Age"] = pd.to_numeric(df_clean["Age"], errors="coerce")

    df_clean["Salary"] = pd.to_numeric(df_clean["Salary"], errors="coerce")

    df_clean["Join_Date"] = pd.to_datetime(
        df_clean["Join_Date"], errors="coerce", infer_datetime_format=True
    )

    df_clean["Department"] = df_clean["Department"].astype("category")

    print("After dtypes:")
    print(df_clean.dtypes)
    print()

    print("Join_Date after conversion:")
    print(df_clean["Join_Date"])
    print()
    return df_clean


def remove_outliers_iqr(df: pd.DataFrame) -> pd.DataFrame:
    """Remove outliers using the Interquartile Range method."""
    print("=" * 60)
    print("Outlier Removal (IQR Method)")
    print("=" * 60)
    numeric_cols: list[str] = df.select_dtypes(include=[np.number]).columns.tolist()
    print(f"Numeric columns: {numeric_cols}")
    print(f"Shape before: {df.shape}")

    df_clean: pd.DataFrame = df.copy()
    outlier_mask: pd.Series = pd.Series(False, index=df.index)

    for col in numeric_cols:
        valid: pd.Series = df_clean[col].dropna()
        if valid.empty:
            continue
        Q1: float = valid.quantile(0.25)
        Q3: float = valid.quantile(0.75)
        IQR: float = Q3 - Q1
        lower: float = Q1 - 1.5 * IQR
        upper: float = Q3 + 1.5 * IQR
        col_outliers: pd.Series = (df_clean[col] < lower) | (df_clean[col] > upper)
        count: int = col_outliers.sum()
        print(f"  {col}: Q1={Q1:.2f}, Q3={Q3:.2f}, IQR={IQR:.2f}, "
              f"bounds=[{lower:.2f}, {upper:.2f}], outliers={count}")
        outlier_mask = outlier_mask | col_outliers

    df_clean = df_clean[~outlier_mask]
    print(f"Total outliers removed: {outlier_mask.sum()}")
    print(f"Shape after: {df_clean.shape}")
    print()
    return df_clean


def remove_outliers_zscore(df: pd.DataFrame) -> pd.DataFrame:
    """Remove outliers using the Z-score method."""
    print("=" * 60)
    print("Outlier Removal (Z-score Method)")
    print("=" * 60)
    numeric_cols: list[str] = df.select_dtypes(include=[np.number]).columns.tolist()
    threshold: float = 3.0
    print(f"Z-score threshold: {threshold}")
    print(f"Shape before: {df.shape}")

    df_clean: pd.DataFrame = df.copy()
    outlier_mask: pd.Series = pd.Series(False, index=df.index)

    for col in numeric_cols:
        valid: pd.Series = df_clean[col].dropna()
        if valid.empty or valid.std() == 0:
            continue
        z_scores: pd.Series = (df_clean[col] - valid.mean()) / valid.std()
        col_outliers: pd.Series = z_scores.abs() > threshold
        count: int = col_outliers.sum()
        print(f"  {col}: mean={valid.mean():.2f}, std={valid.std():.2f}, "
              f"outliers={count}")
        outlier_mask = outlier_mask | col_outliers

    df_clean = df_clean[~outlier_mask]
    print(f"Total outliers removed: {outlier_mask.sum()}")
    print(f"Shape after: {df_clean.shape}")
    print()
    return df_clean


def main() -> NoReturn:
    """Run all data cleaning demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 07: DATA CLEANING")
    print("=" * 60 + "\n")

    dirty: pd.DataFrame = create_dirty_dataset()

    print("=" * 60)
    print("ORIGINAL DIRTY DATASET")
    print("=" * 60)
    print(dirty)
    print()

    cleaned: pd.DataFrame = handle_missing_values(dirty)
    cleaned = handle_duplicates(cleaned)
    cleaned = clean_strings(cleaned)
    cleaned = rename_columns(cleaned)
    cleaned = replace_values(cleaned)
    cleaned = convert_dtypes(cleaned)
    cleaned = remove_outliers_iqr(cleaned)
    cleaned = remove_outliers_zscore(cleaned)

    print("Final cleaned dataset:")
    print(cleaned)
    print()

    print("Module 07 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
