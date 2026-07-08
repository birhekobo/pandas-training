"""
Module 09: Data Aggregation in Pandas
=======================================
Demonstrates groupby, aggregate, pivot_table, and crosstab operations.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any


def create_sample_df() -> pd.DataFrame:
    """Create a sample DataFrame for aggregation demonstrations."""
    np.random.seed(42)
    data: Dict[str, List[Any]] = {
        "Region": np.random.choice(["North", "South", "East", "West"], 100),
        "Category": np.random.choice(["A", "B", "C"], 100),
        "Sales": np.random.randint(100, 1000, 100),
        "Quantity": np.random.randint(1, 50, 100),
        "Discount": np.random.uniform(0, 0.3, 100).round(2),
    }
    df: pd.DataFrame = pd.DataFrame(data)
    print(f"[INFO] Sample DataFrame created with shape: {df.shape}")
    return df


def demonstrate_groupby(df: pd.DataFrame) -> None:
    """Demonstrate single and multi-column groupby operations."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: GroupBy Operations")
        print("=" * 60)

        # Single column groupby
        print("\n[1] Single column groupby - mean Sales by Region:")
        result: pd.Series = df.groupby("Region")["Sales"].mean()
        print(result)

        # Multi-column groupby
        print("\n[2] Multi-column groupby - mean Sales by Region and Category:")
        result2: pd.DataFrame = df.groupby(["Region", "Category"])["Sales"].mean()
        print(result2)

        # Multiple aggregations
        print("\n[3] Multiple aggregations on single column:")
        result3: pd.DataFrame = df.groupby("Region")["Sales"].agg(["mean", "sum", "std", "count"])
        print(result3)

        print("[PASS] demonstrate_groupby completed successfully.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_groupby: {e}")


def demonstrate_aggregate(df: pd.DataFrame) -> None:
    """Demonstrate the .agg() method with multiple functions."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Aggregate (.agg()) Method")
        print("=" * 60)

        # agg with dict mapping
        print("\n[1] Different aggregations per column:")
        agg_dict: Dict[str, List[str]] = {
            "Sales": ["sum", "mean", "max"],
            "Quantity": ["sum", "mean"],
            "Discount": ["mean", "min", "max"],
        }
        result: pd.DataFrame = df.groupby("Region").agg(agg_dict)
        print(result)

        # Named aggregations
        print("\n[2] Named aggregations with .agg():")
        named: pd.DataFrame = df.groupby("Region").agg(
            total_sales=("Sales", "sum"),
            avg_quantity=("Quantity", "mean"),
            max_discount=("Discount", "max"),
        )
        print(named)

        print("[PASS] demonstrate_aggregate completed successfully.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_aggregate: {e}")


def demonstrate_pivot_table(df: pd.DataFrame) -> None:
    """Demonstrate pivot table creation with margins."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Pivot Tables")
        print("=" * 60)

        # Basic pivot table
        print("\n[1] Basic pivot table - mean Sales:")
        pivot: pd.DataFrame = pd.pivot_table(
            df, values="Sales", index="Region", columns="Category", aggfunc="mean"
        )
        print(pivot)

        # Pivot table with margins
        print("\n[2] Pivot table with margins (grand totals):")
        pivot_margins: pd.DataFrame = pd.pivot_table(
            df,
            values="Sales",
            index="Region",
            columns="Category",
            aggfunc="sum",
            margins=True,
            margins_name="Grand Total",
        )
        print(pivot_margins)

        # Multiple values
        print("\n[3] Pivot table with multiple values:")
        pivot_multi: pd.DataFrame = pd.pivot_table(
            df,
            values=["Sales", "Quantity"],
            index="Region",
            columns="Category",
            aggfunc="sum",
            margins=True,
        )
        print(pivot_multi)

        print("[PASS] demonstrate_pivot_table completed successfully.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_pivot_table: {e}")


def demonstrate_crosstab() -> None:
    """Demonstrate crosstab with normalization."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Crosstab")
        print("=" * 60)

        np.random.seed(100)
        region: List[str] = np.random.choice(["North", "South", "East", "West"], 200).tolist()
        category: List[str] = np.random.choice(["A", "B", "C"], 200).tolist()

        # Basic crosstab
        print("\n[1] Basic crosstab - frequency count:")
        ct: pd.DataFrame = pd.crosstab(region, category)
        print(ct)

        # Normalized by index (rows)
        print("\n[2] Crosstab normalized by row (index):")
        ct_row: pd.DataFrame = pd.crosstab(region, category, normalize="index")
        print(ct_row.round(3))

        # Normalized by columns
        print("\n[3] Crosstab normalized by column:")
        ct_col: pd.DataFrame = pd.crosstab(region, category, normalize="columns")
        print(ct_col.round(3))

        # Normalized overall
        print("\n[4] Crosstab normalized overall:")
        ct_all: pd.DataFrame = pd.crosstab(region, category, normalize="all")
        print(ct_all.round(3))

        # With margins
        print("\n[5] Crosstab with margins:")
        ct_margins: pd.DataFrame = pd.crosstab(region, category, margins=True, margins_name="Total")
        print(ct_margins)

        print("[PASS] demonstrate_crosstab completed successfully.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_crosstab: {e}")


def main() -> None:
    """Run all aggregation demonstrations."""
    print("=" * 60)
    print("MODULE 09: DATA AGGREGATION")
    print("=" * 60)

    df: pd.DataFrame = create_sample_df()
    print(df.head(10))

    demonstrate_groupby(df)
    demonstrate_aggregate(df)
    demonstrate_pivot_table(df)
    demonstrate_crosstab()

    print("\n" + "=" * 60)
    print("MODULE 09 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
