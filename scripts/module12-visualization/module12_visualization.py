"""
Module 12: Data Visualization with Pandas and Matplotlib
==========================================================
Demonstrates line, scatter, histogram, bar, box, pie, and area plots.
Saves each plot to the images/ directory.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Any
from pathlib import Path


def create_sample_df() -> pd.DataFrame:
    """Create sample data for all visualization types."""
    np.random.seed(42)

    monthly_sales: pd.DataFrame = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "Product_A": np.random.randint(100, 500, 12),
        "Product_B": np.random.randint(80, 450, 12),
        "Product_C": np.random.randint(60, 400, 12),
    })

    scatter_data: pd.DataFrame = pd.DataFrame({
        "Advertising_Spend": np.random.uniform(1000, 10000, 50).round(0),
        "Sales_Revenue": np.random.uniform(5000, 50000, 50).round(0),
    })
    scatter_data["Sales_Revenue"] = (
        scatter_data["Sales_Revenue"] + scatter_data["Advertising_Spend"] * 2
    )

    categories: pd.DataFrame = pd.DataFrame({
        "Category": ["Electronics", "Clothing", "Food", "Books", "Sports"],
        "Revenue": np.random.randint(10000, 50000, 5),
    })

    regions: pd.DataFrame = pd.DataFrame({
        "Region": ["North", "South", "East", "West"],
        "Q1": np.random.randint(5000, 15000, 4),
        "Q2": np.random.randint(5000, 15000, 4),
        "Q3": np.random.randint(5000, 15000, 4),
        "Q4": np.random.randint(5000, 15000, 4),
    })

    return {
        "monthly_sales": monthly_sales,
        "scatter_data": scatter_data,
        "categories": categories,
        "regions": regions,
    }


def plot_line(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a line plot of monthly sales."""
    try:
        print("\n[1] Creating line plot...")
        df: pd.DataFrame = data["monthly_sales"]
        plt.figure(figsize=(10, 6))
        plt.plot(df["Month"], df["Product_A"], marker="o", label="Product A", color="blue")
        plt.plot(df["Month"], df["Product_B"], marker="s", label="Product B", color="green")
        plt.plot(df["Month"], df["Product_C"], marker="^", label="Product C", color="red")
        plt.title("Monthly Sales by Product", fontsize=14)
        plt.xlabel("Month")
        plt.ylabel("Sales ($)")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        filepath: Path = images_dir / "line_plot.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_line completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_line: {e}")
        plt.close()


def plot_scatter(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a scatter plot of advertising spend vs revenue."""
    try:
        print("\n[2] Creating scatter plot...")
        df: pd.DataFrame = data["scatter_data"]
        plt.figure(figsize=(10, 6))
        plt.scatter(df["Advertising_Spend"], df["Sales_Revenue"],
                    alpha=0.6, c="purple", edgecolors="black", s=80)
        plt.title("Advertising Spend vs Sales Revenue", fontsize=14)
        plt.xlabel("Advertising Spend ($)")
        plt.ylabel("Sales Revenue ($)")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        filepath: Path = images_dir / "scatter_plot.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_scatter completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_scatter: {e}")
        plt.close()


def plot_histogram(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a histogram of sales revenue."""
    try:
        print("\n[3] Creating histogram...")
        df: pd.DataFrame = data["scatter_data"]
        plt.figure(figsize=(10, 6))
        plt.hist(df["Sales_Revenue"], bins=15, color="steelblue",
                 edgecolor="black", alpha=0.7)
        plt.title("Distribution of Sales Revenue", fontsize=14)
        plt.xlabel("Sales Revenue ($)")
        plt.ylabel("Frequency")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        filepath: Path = images_dir / "histogram.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_histogram completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_histogram: {e}")
        plt.close()


def plot_bar(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a bar plot of regional quarterly sales."""
    try:
        print("\n[4] Creating bar plot...")
        df: pd.DataFrame = data["regions"]
        plt.figure(figsize=(10, 6))
        x: np.ndarray = np.arange(len(df["Region"]))
        width: float = 0.2
        plt.bar(x - 1.5 * width, df["Q1"], width, label="Q1", color="gold")
        plt.bar(x - 0.5 * width, df["Q2"], width, label="Q2", color="coral")
        plt.bar(x + 0.5 * width, df["Q3"], width, label="Q3", color="lightgreen")
        plt.bar(x + 1.5 * width, df["Q4"], width, label="Q4", color="skyblue")
        plt.title("Regional Quarterly Sales", fontsize=14)
        plt.xlabel("Region")
        plt.ylabel("Sales ($)")
        plt.xticks(x, df["Region"])
        plt.legend()
        plt.grid(True, alpha=0.3, axis="y")
        plt.tight_layout()
        filepath: Path = images_dir / "bar_plot.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_bar completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_bar: {e}")
        plt.close()


def plot_box(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a box plot of product sales distributions."""
    try:
        print("\n[5] Creating box plot...")
        df: pd.DataFrame = data["monthly_sales"]
        plt.figure(figsize=(10, 6))
        box_data: List[pd.Series] = [df["Product_A"], df["Product_B"], df["Product_C"]]
        bp: dict = plt.boxplot(box_data, labels=["Product A", "Product B", "Product C"],
                               patch_artist=True)
        colors: List[str] = ["lightblue", "lightgreen", "lightcoral"]
        for patch, color in zip(bp["boxes"], colors):
            patch.set_facecolor(color)
        plt.title("Product Sales Distribution", fontsize=14)
        plt.ylabel("Sales ($)")
        plt.grid(True, alpha=0.3, axis="y")
        plt.tight_layout()
        filepath: Path = images_dir / "box_plot.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_box completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_box: {e}")
        plt.close()


def plot_pie(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create a pie chart of revenue by category."""
    try:
        print("\n[6] Creating pie chart...")
        df: pd.DataFrame = data["categories"]
        plt.figure(figsize=(8, 8))
        explode: tuple = (0.05, 0.05, 0.05, 0.05, 0.1)
        plt.pie(df["Revenue"], labels=df["Category"], autopct="%1.1f%%",
                explode=explode, shadow=True, startangle=140)
        plt.title("Revenue Distribution by Category", fontsize=14)
        plt.axis("equal")
        plt.tight_layout()
        filepath: Path = images_dir / "pie_chart.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_pie completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_pie: {e}")
        plt.close()


def plot_area(data: Dict[str, pd.DataFrame], images_dir: Path) -> None:
    """Create an area plot of cumulative product sales."""
    try:
        print("\n[7] Creating area plot...")
        df: pd.DataFrame = data["monthly_sales"]
        plt.figure(figsize=(10, 6))
        plt.stackplot(df["Month"], df["Product_A"], df["Product_B"], df["Product_C"],
                       labels=["Product A", "Product B", "Product C"],
                       colors=["blue", "green", "red"], alpha=0.6)
        plt.title("Cumulative Monthly Sales by Product", fontsize=14)
        plt.xlabel("Month")
        plt.ylabel("Sales ($)")
        plt.legend(loc="upper left")
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        filepath: Path = images_dir / "area_plot.png"
        plt.savefig(filepath)
        plt.close()
        print(f"  Saved: {filepath}")
        print("[PASS] plot_area completed.")
    except Exception as e:
        print(f"[FAIL] Error in plot_area: {e}")
        plt.close()


def main() -> None:
    """Run all visualization demonstrations and save plots."""
    print("=" * 60)
    print("MODULE 12: DATA VISUALIZATION")
    print("=" * 60)

    images_dir: Path = Path(__file__).resolve().parent.parent.parent / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] Images will be saved to: {images_dir}")

    data: Dict[str, pd.DataFrame] = create_sample_df()

    plot_line(data, images_dir)
    plot_scatter(data, images_dir)
    plot_histogram(data, images_dir)
    plot_bar(data, images_dir)
    plot_box(data, images_dir)
    plot_pie(data, images_dir)
    plot_area(data, images_dir)

    print("\n" + "=" * 60)
    print("MODULE 12 DEMONSTRATIONS COMPLETE")
    print(f"All plots saved to: {images_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
