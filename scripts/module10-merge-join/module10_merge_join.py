"""
Module 10: Merging, Joining, and Concatenating DataFrames
===========================================================
Demonstrates merge (inner, outer, left, right), join, and concat operations.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any


def create_dataframes() -> Dict[str, pd.DataFrame]:
    """Create multiple related DataFrames for merge demonstrations."""
    np.random.seed(42)

    customers: pd.DataFrame = pd.DataFrame({
        "CustomerID": range(1, 11),
        "Name": [f"Customer_{i}" for i in range(1, 11)],
        "Region": np.random.choice(["North", "South", "East", "West"], 10),
    })
    print(f"[INFO] Customers DataFrame created with shape: {customers.shape}")

    orders: pd.DataFrame = pd.DataFrame({
        "OrderID": range(101, 120),
        "CustomerID": np.random.choice(range(1, 13), 19),
        "Amount": np.random.randint(50, 500, 19),
        "OrderDate": pd.date_range("2024-01-01", periods=19, freq="D"),
    })
    print(f"[INFO] Orders DataFrame created with shape: {orders.shape}")

    products: pd.DataFrame = pd.DataFrame({
        "ProductID": ["P001", "P002", "P003", "P004", "P005"],
        "ProductName": ["Widget", "Gadget", "Doohickey", "Thingamajig", "Whatchamacallit"],
        "Price": [10.99, 25.49, 15.00, 99.99, 5.75],
    })
    print(f"[INFO] Products DataFrame created with shape: {products.shape}")

    order_details: pd.DataFrame = pd.DataFrame({
        "OrderDetailID": range(1, 16),
        "OrderID": np.random.choice(range(101, 120), 15),
        "ProductID": np.random.choice(["P001", "P002", "P003", "P004", "P005"], 15),
        "Quantity": np.random.randint(1, 10, 15),
    })
    print(f"[INFO] OrderDetails DataFrame created with shape: {order_details.shape}")

    return {"customers": customers, "orders": orders, "products": products, "order_details": order_details}


def demonstrate_merge_inner(dfs: Dict[str, pd.DataFrame]) -> None:
    """Demonstrate inner merge."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Inner Merge")
        print("=" * 60)
        merged: pd.DataFrame = pd.merge(
            dfs["customers"], dfs["orders"], on="CustomerID", how="inner"
        )
        print(f"Inner merge result shape: {merged.shape}")
        print(merged.head(10))
        print("[PASS] demonstrate_merge_inner completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_merge_inner: {e}")


def demonstrate_merge_outer(dfs: Dict[str, pd.DataFrame]) -> None:
    """Demonstrate outer merge."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Outer Merge")
        print("=" * 60)
        merged: pd.DataFrame = pd.merge(
            dfs["customers"], dfs["orders"], on="CustomerID", how="outer", indicator=True
        )
        print(f"Outer merge result shape: {merged.shape}")
        print(merged.head(15))
        print(f"\nMerge indicator counts:")
        print(merged["_merge"].value_counts())
        print("[PASS] demonstrate_merge_outer completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_merge_outer: {e}")


def demonstrate_merge_left(dfs: Dict[str, pd.DataFrame]) -> None:
    """Demonstrate left merge."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Left Merge")
        print("=" * 60)
        left: pd.DataFrame = dfs["orders"]
        right: pd.DataFrame = dfs["order_details"]
        merged: pd.DataFrame = pd.merge(left, right, on="OrderID", how="left")
        print(f"Left merge result shape: {merged.shape}")
        print(merged.head(12))
        print(f"\nNull counts in merged columns:")
        print(merged.isnull().sum())
        print("[PASS] demonstrate_merge_left completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_merge_left: {e}")


def demonstrate_merge_right(dfs: Dict[str, pd.DataFrame]) -> None:
    """Demonstrate right merge."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Right Merge")
        print("=" * 60)
        right: pd.DataFrame = pd.merge(
            dfs["orders"], dfs["customers"], on="CustomerID", how="right"
        )
        print(f"Right merge result shape: {right.shape}")
        print(right.head(12))
        print("[PASS] demonstrate_merge_right completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_merge_right: {e}")


def demonstrate_join() -> None:
    """Demonstrate join on index."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Join on Index")
        print("=" * 60)

        left: pd.DataFrame = pd.DataFrame({
            "A": [1, 2, 3, 4],
            "B": ["w", "x", "y", "z"],
        }, index=["i1", "i2", "i3", "i4"])

        right: pd.DataFrame = pd.DataFrame({
            "C": [10, 20, 30, 40],
            "D": [1.1, 2.2, 3.3, 4.4],
        }, index=["i2", "i3", "i4", "i5"])

        print("Left DataFrame:")
        print(left)
        print("\nRight DataFrame:")
        print(right)

        joined: pd.DataFrame = left.join(right, how="inner")
        print(f"\nInner join result shape: {joined.shape}")
        print(joined)

        joined_outer: pd.DataFrame = left.join(right, how="outer")
        print(f"\nOuter join result shape: {joined_outer.shape}")
        print(joined_outer)

        print("[PASS] demonstrate_join completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_join: {e}")


def demonstrate_concat() -> None:
    """Demonstrate concatenation of DataFrames."""
    try:
        print("\n" + "=" * 60)
        print("DEMONSTRATION: Concatenation")
        print("=" * 60)

        df1: pd.DataFrame = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
        df2: pd.DataFrame = pd.DataFrame({"A": [7, 8, 9], "B": [10, 11, 12]})
        df3: pd.DataFrame = pd.DataFrame({"C": [13, 14, 15], "D": [16, 17, 18]})

        print("df1:")
        print(df1)
        print("\ndf2:")
        print(df2)
        print("\ndf3 (different columns):")
        print(df3)

        # Row-wise concat (vertical)
        concat_rows: pd.DataFrame = pd.concat([df1, df2], axis=0, ignore_index=True)
        print(f"\n[1] Row-wise concat (axis=0):\n{concat_rows}")

        # Column-wise concat (horizontal)
        concat_cols: pd.DataFrame = pd.concat([df1, df2], axis=1)
        print(f"\n[2] Column-wise concat (axis=1):\n{concat_cols}")

        # Concat with different columns
        concat_mixed: pd.DataFrame = pd.concat([df1, df3], axis=0, join="outer")
        print(f"\n[3] Concat with different columns (outer join):\n{concat_mixed}")

        print("[PASS] demonstrate_concat completed.")
    except Exception as e:
        print(f"[FAIL] Error in demonstrate_concat: {e}")


def main() -> None:
    """Run all merge, join, and concatenation demonstrations."""
    print("=" * 60)
    print("MODULE 10: MERGING, JOINING, AND CONCATENATING")
    print("=" * 60)

    dfs: Dict[str, pd.DataFrame] = create_dataframes()

    for key, df in dfs.items():
        print(f"\n--- {key.upper()} DataFrame ---")
        print(df.head())

    demonstrate_merge_inner(dfs)
    demonstrate_merge_outer(dfs)
    demonstrate_merge_left(dfs)
    demonstrate_merge_right(dfs)
    demonstrate_join()
    demonstrate_concat()

    print("\n" + "=" * 60)
    print("MODULE 10 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
