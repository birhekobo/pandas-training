"""Module 08: Data Manipulation with Pandas.

Demonstrates advanced data manipulation techniques including loc, iloc,
query, boolean indexing, apply, map, lambda functions, and assign.
"""

import sys
import numpy as np
import pandas as pd
from typing import Any, NoReturn


def create_sample_df() -> pd.DataFrame:
    """Create and return a sample DataFrame for manipulation demos."""
    rng = np.random.default_rng(seed=42)
    n: int = 20

    df: pd.DataFrame = pd.DataFrame({
        "Employee_ID": range(101, 101 + n),
        "Name": [f"Employee_{i}" for i in range(1, n + 1)],
        "Age": rng.integers(22, 65, size=n),
        "Department": rng.choice(
            ["Engineering", "Marketing", "Sales", "HR", "Finance"], size=n
        ),
        "Salary": rng.integers(40000, 120000, size=n),
        "Years_Experience": rng.integers(0, 40, size=n),
        "Performance_Score": rng.uniform(1.0, 5.0, size=n).round(1),
    })
    return df


def demonstrate_loc(df: pd.DataFrame) -> None:
    """Demonstrate label-based indexing with .loc."""
    print("=" * 60)
    print("loc - Label-based Indexing")
    print("=" * 60)
    print("Original DataFrame:")
    print(df.head())
    print()

    print("df.loc[0:4, ['Name', 'Department', 'Salary']]:")
    print(df.loc[0:4, ["Name", "Department", "Salary"]])
    print()

    print("df.loc[df['Department'] == 'Engineering']:")
    print(df.loc[df["Department"] == "Engineering", ["Name", "Department", "Salary"]])
    print()

    df2: pd.DataFrame = df.set_index("Employee_ID")
    print("After set_index('Employee_ID'):")
    print("df2.loc[101:105]:")
    print(df2.loc[101:105])
    print()


def demonstrate_iloc(df: pd.DataFrame) -> None:
    """Demonstrate integer position-based indexing with .iloc."""
    print("=" * 60)
    print("iloc - Integer-based Indexing")
    print("=" * 60)
    print("df.iloc[0]  (first row):")
    print(df.iloc[0])
    print()

    print("df.iloc[0:3, 0:4]  (first 3 rows, first 4 columns):")
    print(df.iloc[0:3, 0:4])
    print()

    print("df.iloc[:, -1]  (last column):")
    print(df.iloc[:, -1])
    print()

    print("df.iloc[[0, 5, 10], [1, 3, 4]]  (specific rows and columns):")
    print(df.iloc[[0, 5, 10], [1, 3, 4]])
    print()


def demonstrate_query(df: pd.DataFrame) -> None:
    """Demonstrate the query() method for filtering."""
    print("=" * 60)
    print("query() Method")
    print("=" * 60)
    print("Original count:", len(df))
    print()

    result: pd.DataFrame = df.query("Age > 30 and Salary > 60000")
    print('query("Age > 30 and Salary > 60000"):')
    print(result[["Name", "Age", "Salary"]])
    print(f"Count: {len(result)}")
    print()

    result2: pd.DataFrame = df.query(
        "Department == 'Engineering' and Performance_Score >= 4.0"
    )
    print("query(\"Department == 'Engineering' and Performance_Score >= 4.0\"):")
    print(result2[["Name", "Department", "Performance_Score"]])
    print(f"Count: {len(result2)}")
    print()

    min_sal: int = 70000
    result3: pd.DataFrame = df.query("Salary > @min_sal")
    print(f'query("Salary > @min_sal")  (min_sal={min_sal}):')
    print(result3[["Name", "Salary"]])
    print(f"Count: {len(result3)}")
    print()


def demonstrate_boolean_indexing(df: pd.DataFrame) -> None:
    """Demonstrate boolean indexing techniques."""
    print("=" * 60)
    print("Boolean Indexing")
    print("=" * 60)

    mask1: pd.Series = df["Age"] < 30
    print("df[df['Age'] < 30]:")
    print(df[mask1][["Name", "Age"]])
    print(f"Count: {mask1.sum()}")
    print()

    mask2: pd.Series = df["Department"].isin(["Engineering", "Finance"])
    print('df[df["Department"].isin(["Engineering", "Finance"])]:')
    print(df[mask2][["Name", "Department"]])
    print(f"Count: {mask2.sum()}")
    print()

    mask3: pd.Series = (
        (df["Years_Experience"] >= 5) &
        (df["Years_Experience"] <= 15) &
        (df["Performance_Score"] > 3.5)
    )
    print("Combined mask (Experience 5-15yrs AND Performance > 3.5):")
    print(df[mask3][["Name", "Years_Experience", "Performance_Score"]])
    print(f"Count: {mask3.sum()}")
    print()

    print("Using .loc with boolean mask for column selection:")
    print(df.loc[mask2, ["Name", "Salary", "Performance_Score"]])
    print()


def demonstrate_apply(df: pd.DataFrame) -> None:
    """Demonstrate the apply() method for row/column operations."""
    print("=" * 60)
    print("apply() Method")
    print("=" * 60)

    def salary_category(salary: float) -> str:
        """Categorise salary into bands."""
        if salary < 50000:
            return "Low"
        elif salary < 80000:
            return "Medium"
        elif salary < 100000:
            return "High"
        else:
            return "Top"

    df_copy: pd.DataFrame = df.copy()
    df_copy["Salary_Category"] = df_copy["Salary"].apply(salary_category)
    print("Salary categories via apply():")
    print(df_copy[["Name", "Salary", "Salary_Category"]].head(10))
    print()

    df_copy["Age_Score_Ratio"] = df_copy.apply(
        lambda row: row["Age"] / row["Performance_Score"]
        if row["Performance_Score"] > 0 else np.nan,
        axis=1,
    )
    print("Age / Performance_Score via apply(axis=1):")
    print(df_copy[["Name", "Age", "Performance_Score", "Age_Score_Ratio"]].head(10))
    print()


def demonstrate_map(df: pd.DataFrame) -> None:
    """Demonstrate the map() method for Series transformations."""
    print("=" * 60)
    print("map() Method")
    print("=" * 60)

    dept_bonus: dict[str, float] = {
        "Engineering": 0.15,
        "Marketing": 0.10,
        "Sales": 0.12,
        "HR": 0.08,
        "Finance": 0.12,
    }

    df_copy: pd.DataFrame = df.copy()
    df_copy["Bonus_Pct"] = df_copy["Department"].map(dept_bonus)
    df_copy["Bonus_Amount"] = (df_copy["Salary"] * df_copy["Bonus_Pct"]).round(2)

    print("Department bonus mapping:")
    print(df_copy[["Name", "Department", "Salary", "Bonus_Pct", "Bonus_Amount"]].head(10))
    print()

    perf_labels: dict[float, str] = {
        1.0: "Poor", 1.5: "Poor",
        2.0: "Below Average", 2.5: "Below Average",
        3.0: "Average", 3.5: "Average",
        4.0: "Good", 4.5: "Good",
        5.0: "Excellent",
    }
    df_copy["Rating_Label"] = df_copy["Performance_Score"].map(perf_labels)

    print("Performance score mapping:")
    print(df_copy[["Name", "Performance_Score", "Rating_Label"]].head(10))
    print()


def demonstrate_lambda(df: pd.DataFrame) -> None:
    """Demonstrate lambda functions for inline transformations."""
    print("=" * 60)
    print("Lambda Functions")
    print("=" * 60)

    df_copy: pd.DataFrame = df.copy()

    df_copy["Age_Group"] = df_copy["Age"].apply(
        lambda x: "Junior" if x < 30 else ("Mid" if x < 45 else "Senior")
    )
    print("Age groups via lambda:")
    print(df_copy[["Name", "Age", "Age_Group"]].head(10))
    print()

    df_copy["Salary_K"] = df_copy["Salary"].apply(lambda x: round(x / 1000, 1))
    print("Salary in thousands via lambda:")
    print(df_copy[["Name", "Salary", "Salary_K"]].head(10))
    print()

    df_copy["Experience_Level"] = df_copy["Years_Experience"].apply(
        lambda yrs: "Entry" if yrs < 3
        else ("Intermediate" if yrs < 7
              else ("Senior" if yrs < 15 else "Expert"))
    )
    print("Experience levels via lambda:")
    print(df_copy[["Name", "Years_Experience", "Experience_Level"]].head(10))
    print()


def demonstrate_assign(df: pd.DataFrame) -> None:
    """Demonstrate the assign() method for creating new columns."""
    print("=" * 60)
    print("assign() Method")
    print("=" * 60)

    df_new: pd.DataFrame = df.assign(
        Salary_Monthly=lambda d: (d["Salary"] / 12).round(2),
        Age_Decade=lambda d: (d["Age"] // 10) * 10,
        Is_High_Performer=lambda d: d["Performance_Score"] >= 4.0,
        Salary_per_YearExp=lambda d: (d["Salary"] / d["Years_Experience"].replace(0, np.nan)).round(2),
        Full_Label=lambda d: d["Name"] + " (" + d["Department"] + ", $" + d["Salary"].astype(str) + ")",
    )

    print("New columns via assign():")
    display_cols: list[str] = [
        "Name", "Salary", "Salary_Monthly", "Age", "Age_Decade",
        "Performance_Score", "Is_High_Performer", "Salary_per_YearExp",
    ]
    print(df_new[display_cols].head(10))
    print()

    print("Full_Label sample:")
    print(df_new["Full_Label"].head(10))
    print()


def main() -> NoReturn:
    """Run all data manipulation demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 08: DATA MANIPULATION")
    print("=" * 60 + "\n")

    df: pd.DataFrame = create_sample_df()

    print("=" * 60)
    print("SAMPLE DATASET")
    print("=" * 60)
    print(df)
    print()

    demonstrate_loc(df)
    demonstrate_iloc(df)
    demonstrate_query(df)
    demonstrate_boolean_indexing(df)
    demonstrate_apply(df)
    demonstrate_map(df)
    demonstrate_lambda(df)
    demonstrate_assign(df)

    print("Module 08 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
