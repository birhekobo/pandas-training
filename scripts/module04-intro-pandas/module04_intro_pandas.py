"""Module 04: Introduction to Pandas.

Demonstrates the core Pandas data structures: Series and DataFrame.
Covers creation, inspection, selection, filtering, and sorting.
"""

import sys
import numpy as np
import pandas as pd
from typing import Any, NoReturn


def create_series() -> pd.Series:
    """Create and display Series from various inputs."""
    print("=" * 60)
    print("Series Creation")
    print("=" * 60)

    s1: pd.Series = pd.Series([10, 20, 30, 40, 50], name="numbers")
    print("From list:")
    print(s1)
    print()

    s2: pd.Series = pd.Series({"a": 1, "b": 2, "c": 3}, name="dict_series")
    print("From dict:")
    print(s2)
    print()

    s3: pd.Series = pd.Series(5, index=range(4), name="scalar")
    print("From scalar with index:")
    print(s3)
    print()

    s4: pd.Series = pd.Series(
        np.random.default_rng().standard_normal(5),
        index=["A", "B", "C", "D", "E"],
        name="random",
    )
    print("From numpy array with custom index:")
    print(s4)
    print()

    return s1


def create_dataframe() -> pd.DataFrame:
    """Create and display DataFrames from various inputs."""
    print("=" * 60)
    print("DataFrame Creation")
    print("=" * 60)

    df_dict: pd.DataFrame = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "Salary": [50000, 60000, 70000],
    })
    print("From dict of lists:")
    print(df_dict)
    print()

    df_list: pd.DataFrame = pd.DataFrame([
        {"Name": "Alice", "Age": 25, "Salary": 50000},
        {"Name": "Bob", "Age": 30, "Salary": 60000},
        {"Name": "Charlie", "Age": 35, "Salary": 70000},
    ])
    print("From list of dicts:")
    print(df_list)
    print()

    rng = np.random.default_rng(seed=42)
    arr: np.ndarray = rng.integers(0, 100, size=(5, 3))
    df_np: pd.DataFrame = pd.DataFrame(
        arr, columns=["A", "B", "C"],
        index=pd.RangeIndex(start=1, stop=6, name="idx"),
    )
    print("From numpy array:")
    print(df_np)
    print()

    return df_dict


def select_data(df: pd.DataFrame) -> None:
    """Demonstrate loc and iloc based selection on a DataFrame."""
    print("=" * 60)
    print("Data Selection (loc / iloc)")
    print("=" * 60)

    print("Original DataFrame:")
    print(df)
    print()

    print("df.loc[0]  (label-based, first row):")
    print(df.loc[0])
    print()

    print("df.iloc[0] (position-based, first row):")
    print(df.iloc[0])
    print()

    print("df.loc[[0, 2], ['Name', 'Salary']]:")
    print(df.loc[[0, 2], ["Name", "Salary"]])
    print()

    print("df.iloc[0:2, 0:2]:")
    print(df.iloc[0:2, 0:2])
    print()

    print("df.iloc[:, -1]  (last column):")
    print(df.iloc[:, -1])
    print()


def filter_data(df: pd.DataFrame) -> None:
    """Demonstrate boolean indexing and conditional filtering."""
    print("=" * 60)
    print("Boolean Filtering")
    print("=" * 60)

    print("Original DataFrame:")
    print(df)
    print()

    mask: pd.Series = df["Age"] > 25
    print(f"Boolean mask (Age > 25):")
    print(mask)
    print()

    print("Filtered DataFrame (Age > 25):")
    print(df[mask])
    print()

    print("Multiple conditions (Age > 25 AND Salary > 55000):")
    print(df[(df["Age"] > 25) & (df["Salary"] > 55000)])
    print()

    print("Using query() method:")
    print(df.query("Age > 25 and Salary > 55000"))
    print()

    print("Using isin():")
    print(df[df["Name"].isin(["Alice", "Charlie"])])
    print()


def sort_data(df: pd.DataFrame) -> None:
    """Demonstrate sorting by column values."""
    print("=" * 60)
    print("Sorting Data")
    print("=" * 60)

    print("Original DataFrame:")
    print(df)
    print()

    print("Sorted by Age (ascending):")
    print(df.sort_values(by="Age"))
    print()

    print("Sorted by Salary (descending):")
    print(df.sort_values(by="Salary", ascending=False))
    print()

    print("Sorted by Age then Salary:")
    print(df.sort_values(by=["Age", "Salary"], ascending=[True, False]))
    print()

    print("Sort by index:")
    print(df.sort_index(ascending=False))
    print()


def main() -> NoReturn:
    """Run all Module 04 demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 04: INTRODUCTION TO PANDAS")
    print("=" * 60 + "\n")

    s: pd.Series = create_series()
    df: pd.DataFrame = create_dataframe()
    select_data(df)
    filter_data(df)
    sort_data(df)

    print("Module 04 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
