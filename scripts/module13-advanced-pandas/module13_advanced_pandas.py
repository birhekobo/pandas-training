"""
Module 13: Advanced Pandas Techniques
=======================================
Demonstrates MultiIndex, window functions (expanding, ewm),
categorical data, and performance optimization.
"""

import pandas as pd
import numpy as np
import time
from typing import Dict, Any


def demonstrate_multiindex() -> None:
    """Demonstrate MultiIndex DataFrames with .xs() and .swaplevel()."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: MultiIndex DataFrames")
        print("=" * 60)

        arrays: list = [
            ["North", "North", "South", "South", "East", "East"],
            ["A", "B", "A", "B", "A", "B"],
        ]
        index: pd.MultiIndex = pd.MultiIndex.from_arrays(arrays, names=["Region", "Product"])
        df: pd.DataFrame = pd.DataFrame({
            "Sales": np.random.randint(100, 500, 6),
            "Quantity": np.random.randint(10, 100, 6),
        }, index=index)
        print("[1] MultiIndex DataFrame:")
        print(df)

        # .xs() cross-section
        north_data: pd.DataFrame = df.xs("North", level="Region")
        print(f"\n[2] Cross-section of 'North' using .xs():\n{north_data}")

        product_a: pd.DataFrame = df.xs("A", level="Product")
        print(f"\n[3] Cross-section of Product 'A':\n{product_a}")

        # .swaplevel()
        swapped: pd.DataFrame = df.swaplevel()
        print(f"\n[4] Swapped levels (Product, Region):\n{swapped}")

        # Sort index after swap
        sorted_swapped: pd.DataFrame = swapped.sort_index()
        print(f"\n[5] Sorted after swap:\n{sorted_swapped}")

        # Groupby on MultiIndex levels
        grouped: pd.Series = df.groupby(level="Region")["Sales"].sum()
        print(f"\n[6] Groupby on Region level:\n{grouped}")

        print("[PASS] demonstrate_multiindex completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_multiindex: {e}")


def demonstrate_window_functions() -> None:
    """Demonstrate .expanding() and .ewm() window functions."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Window Functions (.expanding(), .ewm())")
        print("=" * 60)

        np.random.seed(42)
        series: pd.Series = pd.Series(np.random.randint(10, 100, 20), name="Values")
        print("Original series:")
        print(series)

        # Expanding window
        expanding_mean: pd.Series = series.expanding().mean()
        print(f"\n[1] Expanding mean:\n{expanding_mean}")

        expanding_sum: pd.Series = series.expanding().sum()
        print(f"\n[2] Expanding sum:\n{expanding_sum}")

        # Exponentially Weighted Moving (EWM)
        ewm_mean: pd.Series = series.ewm(span=5, adjust=False).mean()
        print(f"\n[3] EWM (span=5):\n{ewm_mean}")

        ewm_std: pd.Series = series.ewm(span=5, adjust=False).std()
        print(f"\n[4] EWM std (span=5):\n{ewm_std}")

        # Comparison
        print("\n[5] Comparison of cumulative methods:")
        comparison: pd.DataFrame = pd.DataFrame({
            "Original": series,
            "Expanding_Mean": expanding_mean.round(2),
            "EWM_Mean": ewm_mean.round(2),
        })
        print(comparison)

        print("[PASS] demonstrate_window_functions completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_window_functions: {e}")


def demonstrate_categorical() -> None:
    """Demonstrate categorical data creation and manipulation."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Categorical Data")
        print("=" * 60)

        np.random.seed(42)
        categories: pd.CategoricalDtype = pd.CategoricalDtype(
            categories=["low", "medium", "high"], ordered=True
        )
        series: pd.Series = pd.Series(
            np.random.choice(["low", "medium", "high"], 20),
            dtype=categories
        )
        print("[1] Categorical series:")
        print(series)
        print(f"   Categories: {series.cat.categories.tolist()}")
        print(f"   Ordered: {series.cat.ordered}")

        # Value counts respects category order
        print(f"\n[2] Value counts (ordered):")
        print(series.value_counts())

        # Memory comparison
        obj_series: pd.Series = pd.Series(
            np.random.choice(["low", "medium", "high"], 100000)
        )
        cat_series: pd.Series = obj_series.astype(pd.CategoricalDtype(
            categories=["low", "medium", "high"], ordered=True
        ))
        print(f"\n[3] Memory usage comparison (100k elements):")
        print(f"   Object dtype: {obj_series.memory_usage(deep=True) / 1024:.2f} KB")
        print(f"   Categorical dtype: {cat_series.memory_usage(deep=True) / 1024:.2f} KB")

        # Category operations
        codes: pd.Index = series.cat.codes
        print(f"\n[4] Category codes:\n{codes}")

        # Rename categories
        renamed: pd.Series = series.cat.rename_categories({
            "low": "L", "medium": "M", "high": "H"
        })
        print(f"\n[5] Renamed categories:\n{renamed}")

        print("[PASS] demonstrate_categorical completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_categorical: {e}")


def demonstrate_optimization() -> None:
    """Compare vectorized vs loop performance with timing."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Performance Optimization")
        print("=" * 60)

        n: int = 1_000_000
        np.random.seed(42)
        df: pd.DataFrame = pd.DataFrame({
            "A": np.random.rand(n),
            "B": np.random.rand(n),
        })

        # Vectorized operation
        start_vec: float = time.time()
        result_vec: pd.Series = df["A"] * df["B"] + df["A"] ** 2
        vec_time: float = time.time() - start_vec
        print(f"[1] Vectorized operation ({n:,} rows):")
        print(f"    Time: {vec_time:.4f} seconds")

        # Loop operation
        start_loop: float = time.time()
        result_loop: list = []
        for i in range(len(df)):
            result_loop.append(df["A"].iloc[i] * df["B"].iloc[i] + df["A"].iloc[i] ** 2)
        loop_time: float = time.time() - start_loop
        print(f"[2] Loop operation ({n:,} rows):")
        print(f"    Time: {loop_time:.4f} seconds")

        # Speedup factor
        speedup: float = loop_time / vec_time
        print(f"\n[3] Performance comparison:")
        print(f"    Vectorized:  {vec_time:.4f}s")
        print(f"    Loop:        {loop_time:.4f}s")
        print(f"    Speedup:     {speedup:.1f}x")
        print(f"    Results match: {np.allclose(result_vec, result_loop)}")

        # Using .apply()
        start_apply: float = time.time()
        result_apply: pd.Series = df.apply(
            lambda row: row["A"] * row["B"] + row["A"] ** 2, axis=1
        )
        apply_time: float = time.time() - start_apply
        print(f"\n[4] .apply() operation ({n:,} rows):")
        print(f"    Time: {apply_time:.4f} seconds")
        print(f"    Speedup vs loop: {loop_time / apply_time:.1f}x")
        print(f"    Results match: {np.allclose(result_vec, result_apply)}")

        print("\n[PASS] demonstrate_optimization completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_optimization: {e}")


def main() -> None:
    """Run all advanced pandas demonstrations."""
    print("=" * 60)
    print("MODULE 13: ADVANCED PANDAS TECHNIQUES")
    print("=" * 60)

    demonstrate_multiindex()
    demonstrate_window_functions()
    demonstrate_categorical()
    demonstrate_optimization()

    print("\n" + "=" * 60)
    print("MODULE 13 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
