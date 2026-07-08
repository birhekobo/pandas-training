"""Module 06: Data Inspection with Pandas.

Demonstrates key DataFrame inspection methods including head/tail,
info, describe, shape, dtypes, memory usage, missing values, and
unique value counts.
"""

import sys
import numpy as np
import pandas as pd
from typing import Any, NoReturn


def create_sample_df() -> pd.DataFrame:
    """Create and return a sample DataFrame for inspection demos."""
    rng = np.random.default_rng(seed=42)
    n: int = 1000

    df: pd.DataFrame = pd.DataFrame({
        "id": range(1, n + 1),
        "name": [f"Person_{i}" for i in range(1, n + 1)],
        "age": rng.integers(18, 80, size=n).astype(float),
        "salary": rng.normal(loc=60000, scale=15000, size=n).round(2),
        "department": rng.choice(
            ["Engineering", "Marketing", "Sales", "HR", "Finance"], size=n
        ),
        "start_date": pd.date_range("2015-01-01", periods=n, freq="D"),
        "is_active": rng.choice([True, False], size=n, p=[0.85, 0.15]),
    })

    idx: np.ndarray = rng.choice(df.index, size=30, replace=False)
    df.loc[idx, "age"] = np.nan

    idx2: np.ndarray = rng.choice(df.index, size=15, replace=False)
    df.loc[idx2, "salary"] = np.nan

    return df


def demonstrate_head_tail(df: pd.DataFrame) -> None:
    """Show head() and tail() output."""
    print("=" * 60)
    print("head() and tail()")
    print("=" * 60)
    print("First 5 rows (head()):")
    print(df.head())
    print()
    print("Last 3 rows (tail(3)):")
    print(df.tail(3))
    print()


def demonstrate_info(df: pd.DataFrame) -> None:
    """Show DataFrame.info() output."""
    print("=" * 60)
    print("DataFrame Info")
    print("=" * 60)
    df.info(verbose=True, show_counts=True)
    print()


def demonstrate_describe(df: pd.DataFrame) -> None:
    """Show DataFrame.describe() output."""
    print("=" * 60)
    print("Descriptive Statistics (describe())")
    print("=" * 60)
    print("Numeric columns:")
    print(df.describe(include=[np.number]))
    print()
    print("Categorical columns:")
    print(df.describe(include=["object", "category", "bool"]))
    print()
    print("All columns (transposed):")
    print(df.describe(include="all").T)
    print()


def demonstrate_shape_dtypes(df: pd.DataFrame) -> None:
    """Show DataFrame shape and dtypes."""
    print("=" * 60)
    print("Shape & Dtypes")
    print("=" * 60)
    print(f"Shape               : {df.shape}")
    print(f"Number of rows      : {df.shape[0]}")
    print(f"Number of columns   : {df.shape[1]}")
    print(f"Number of elements  : {df.size}")
    print(f"Column names        : {list(df.columns)}")
    print(f"Index range         : {df.index.min()} to {df.index.max()}")
    print(f"Index name          : {df.index.name}")
    print()
    print("Data types:")
    print(df.dtypes)
    print()


def demonstrate_memory_usage(df: pd.DataFrame) -> None:
    """Show DataFrame memory usage."""
    print("=" * 60)
    print("Memory Usage")
    print("=" * 60)
    print("Per column (deep=True):")
    print(df.memory_usage(deep=True))
    print()
    total_mem: int = df.memory_usage(deep=True).sum()
    print(f"Total memory usage  : {total_mem:,} bytes")
    print(f"Total memory usage  : {total_mem / 1024:.2f} KB")
    print(f"Total memory usage  : {total_mem / (1024 ** 2):.4f} MB")
    print(f"Per row average     : {total_mem / len(df):.2f} bytes/row")
    print()


def demonstrate_missing_values(df: pd.DataFrame) -> None:
    """Show missing value analysis."""
    print("=" * 60)
    print("Missing Values")
    print("=" * 60)
    print("Count of nulls per column:")
    print(df.isna().sum())
    print()
    print("Percentage of nulls per column:")
    print((df.isna().mean() * 100).round(2))
    print()
    print(f"Total nulls in DataFrame : {df.isna().sum().sum()}")
    print(f"Total non-null values    : {df.notna().sum().sum()}")
    print()

    missing_df: pd.DataFrame = df.isna().sum().to_frame("missing_count")
    missing_df["missing_pct"] = (missing_df["missing_count"] / len(df) * 100).round(2)
    print("Missing value summary:")
    print(missing_df[missing_df["missing_count"] > 0])
    print()


def demonstrate_unique_values(df: pd.DataFrame) -> None:
    """Show unique value counts for categorical columns."""
    print("=" * 60)
    print("Unique Values")
    print("=" * 60)

    cat_cols: list[str] = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    for col in cat_cols:
        print(f"Column: {col}")
        print(f"  Unique count : {df[col].nunique()}")
        print(f"  Value counts:")
        print(df[col].value_counts().to_string())
        print()


def main() -> NoReturn:
    """Run all data inspection demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 06: DATA INSPECTION")
    print("=" * 60 + "\n")

    df: pd.DataFrame = create_sample_df()

    demonstrate_head_tail(df)
    demonstrate_info(df)
    demonstrate_describe(df)
    demonstrate_shape_dtypes(df)
    demonstrate_memory_usage(df)
    demonstrate_missing_values(df)
    demonstrate_unique_values(df)

    print("Module 06 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
