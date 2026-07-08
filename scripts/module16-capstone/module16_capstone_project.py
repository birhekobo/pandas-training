"""
Module 16: Capstone Project - Comprehensive Climate & Agriculture Analysis
=============================================================================
A full data analysis pipeline: load, inspect, clean, explore, engineer features,
perform time series analysis, create visualizations, generate summary, and export.
Uses a synthetic climate/agriculture dataset.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, Any, Tuple
from pathlib import Path


DATA_DIR: Path = Path(__file__).resolve().parent.parent.parent / "book"


def ensure_dir() -> None:
    """Ensure the data output directory exists."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] Output directory: {DATA_DIR}")


def load_data() -> pd.DataFrame:
    """Generate and return a synthetic climate/agriculture dataset."""
    try:
        print("\n" + "=" * 60)
        print("STEP 1: LOAD DATA")
        print("=" * 60)
        np.random.seed(123)
        n: int = 5000
        df: pd.DataFrame = pd.DataFrame({
            "Date": pd.date_range("2015-01-01", periods=n, freq="D"),
            "Region": np.random.choice(["North", "South", "East", "West"], n),
            "Crop_Type": np.random.choice(["Maize", "Wheat", "Rice", "Soybean"], n),
            "Temperature_C": np.round(np.random.normal(25, 8, n), 1),
            "Rainfall_mm": np.round(np.random.exponential(5, n), 1),
            "Humidity_Pct": np.round(np.random.uniform(20, 95, n), 1),
            "Wind_Speed_kmh": np.round(np.random.exponential(15, n), 1),
            "Soil_Moisture_Pct": np.round(np.random.uniform(10, 60, n), 1),
            "Fertilizer_kg": np.round(np.random.uniform(0, 200, n), 1),
            "Pesticide_Use": np.random.choice([True, False], n, p=[0.3, 0.7]),
            "Yield_tons_per_ha": np.round(np.random.uniform(1, 12, n), 2),
        })

        # Introduce some missing values
        mask: np.ndarray = np.random.random(n) < 0.02
        df.loc[mask, "Rainfall_mm"] = np.nan
        mask2: np.ndarray = np.random.random(n) < 0.01
        df.loc[mask2, "Soil_Moisture_Pct"] = np.nan

        print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
        print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
        return df
    except Exception as e:
        print(f"[FAIL] Error in load_data: {e}")
        return pd.DataFrame()


def inspect_data(df: pd.DataFrame) -> pd.DataFrame:
    """Inspect the dataset: shape, info, describe, missing values."""
    try:
        print("\n" + "=" * 60)
        print("STEP 2: INSPECT DATA")
        print("=" * 60)

        print(f"\nShape: {df.shape}")
        print(f"\nColumn names:\n{df.columns.tolist()}")
        print(f"\nData types:\n{df.dtypes}")

        print(f"\nFirst 5 rows:")
        print(df.head())

        print(f"\nSummary statistics:")
        print(df.describe())

        print(f"\nMissing values per column:")
        missing: pd.Series = df.isnull().sum()
        print(missing[missing > 0] if missing.any() else "  No missing values")

        return df
    except Exception as e:
        print(f"[FAIL] Error in inspect_data: {e}")
        return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the dataset: handle missing values, outliers, and data types."""
    try:
        print("\n" + "=" * 60)
        print("STEP 3: CLEAN DATA")
        print("=" * 60)

        df_clean: pd.DataFrame = df.copy()

        # Fill missing numerical values with median
        num_cols: list = df_clean.select_dtypes(include=[np.number]).columns.tolist()
        for col in num_cols:
            if df_clean[col].isnull().sum() > 0:
                median_val: float = df_clean[col].median()
                df_clean[col] = df_clean[col].fillna(median_val)
                print(f"  Filled missing '{col}' with median: {median_val}")

        # Cap outliers at 99th percentile for Yield
        cap: float = df_clean["Yield_tons_per_ha"].quantile(0.99)
        outlier_count: int = int((df_clean["Yield_tons_per_ha"] > cap).sum())
        df_clean["Yield_tons_per_ha"] = df_clean["Yield_tons_per_ha"].clip(upper=cap)
        print(f"  Capped {outlier_count} yield outliers at 99th percentile: {cap}")

        # Ensure proper dtypes
        df_clean["Date"] = pd.to_datetime(df_clean["Date"])
        df_clean["Crop_Type"] = df_clean["Crop_Type"].astype("category")
        df_clean["Region"] = df_clean["Region"].astype("category")

        print(f"  Cleaned shape: {df_clean.shape}")
        print(f"  Remaining missing: {df_clean.isnull().sum().sum()}")

        return df_clean
    except Exception as e:
        print(f"[FAIL] Error in clean_data: {e}")
        return df


def exploratory_analysis(df: pd.DataFrame) -> Dict[str, Any]:
    """Perform exploratory data analysis and return summary statistics."""
    try:
        print("\n" + "=" * 60)
        print("STEP 4: EXPLORATORY ANALYSIS")
        print("=" * 60)

        insights: Dict[str, Any] = {}

        # Yield by region
        yield_by_region: pd.DataFrame = df.groupby("Region", observed=True)["Yield_tons_per_ha"].agg(
            ["mean", "std", "min", "max"]
        ).round(2)
        print(f"\nYield by Region:")
        print(yield_by_region)
        insights["yield_by_region"] = yield_by_region

        # Yield by crop
        yield_by_crop: pd.DataFrame = df.groupby("Crop_Type", observed=True)["Yield_tons_per_ha"].agg(
            ["mean", "std", "min", "max"]
        ).round(2)
        print(f"\nYield by Crop Type:")
        print(yield_by_crop)
        insights["yield_by_crop"] = yield_by_crop

        # Correlation matrix
        corr: pd.DataFrame = df.select_dtypes(include=[np.number]).corr()
        print(f"\nCorrelation with Yield:")
        yield_corr: pd.Series = corr["Yield_tons_per_ha"].drop("Yield_tons_per_ha").sort_values(ascending=False)
        print(yield_corr)
        insights["yield_correlation"] = yield_corr

        # Pesticide impact
        pest_impact: pd.DataFrame = df.groupby("Pesticide_Use", observed=True)["Yield_tons_per_ha"].mean().round(2)
        print(f"\nAverage Yield by Pesticide Use:")
        print(pest_impact)
        insights["pesticide_impact"] = pest_impact

        return insights
    except Exception as e:
        print(f"[FAIL] Error in exploratory_analysis: {e}")
        return {}


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """Engineer new features from existing data."""
    try:
        print("\n" + "=" * 60)
        print("STEP 5: FEATURE ENGINEERING")
        print("=" * 60)

        df_feat: pd.DataFrame = df.copy()

        # Ensure Date is index for time-based features
        df_feat.set_index("Date", inplace=True)

        # Temporal features
        df_feat["Year"] = df_feat.index.year
        df_feat["Month"] = df_feat.index.month
        df_feat["Season"] = df_feat["Month"].map({
            12: "Winter", 1: "Winter", 2: "Winter",
            3: "Spring", 4: "Spring", 5: "Spring",
            6: "Summer", 7: "Summer", 8: "Summer",
            9: "Fall", 10: "Fall", 11: "Fall",
        })

        # Ratio features
        df_feat["Rain_Temp_Ratio"] = (df_feat["Rainfall_mm"] / (df_feat["Temperature_C"] + 1)).round(3)
        df_feat["Fertilizer_Efficiency"] = (
            df_feat["Yield_tons_per_ha"] / (df_feat["Fertilizer_kg"] + 1)
        ).round(3)

        # Rolling features (7-day)
        df_feat["Temp_7d_Avg"] = df_feat["Temperature_C"].rolling(7, min_periods=1).mean().round(1)
        df_feat["Rain_7d_Sum"] = df_feat["Rainfall_mm"].rolling(7, min_periods=1).sum().round(1)

        # Reset index
        df_feat.reset_index(inplace=True)

        print(f"New features added:")
        print(f"  - Year, Month, Season (temporal)")
        print(f"  - Rain_Temp_Ratio, Fertilizer_Efficiency (ratios)")
        print(f"  - Temp_7d_Avg, Rain_7d_Sum (rolling)")
        print(f"  Feature-engineered shape: {df_feat.shape}")

        return df_feat
    except Exception as e:
        print(f"[FAIL] Error in feature_engineering: {e}")
        return df


def time_series_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Perform time series analysis on the dataset."""
    try:
        print("\n" + "=" * 60)
        print("STEP 6: TIME SERIES ANALYSIS")
        print("=" * 60)

        ts_df: pd.DataFrame = df.copy()
        ts_df.set_index("Date", inplace=True)

        # Monthly aggregation
        monthly: pd.DataFrame = ts_df.resample("ME").agg({
            "Temperature_C": "mean",
            "Rainfall_mm": "sum",
            "Yield_tons_per_ha": "mean",
            "Fertilizer_kg": "sum",
        }).round(2)

        print("\nMonthly averages (first 12):")
        print(monthly.head(12))

        # Yield trend
        yearly: pd.DataFrame = ts_df.resample("YE")["Yield_tons_per_ha"].agg(["mean", "std", "min", "max"]).round(2)
        print(f"\nYearly Yield Statistics:")
        print(yearly)

        # Rolling 30-day yield average
        rolling: pd.Series = ts_df["Yield_tons_per_ha"].rolling(30).mean()
        print(f"\nRolling 30-day yield (first 40 values):")
        print(rolling.dropna().head(40))

        ts_df.reset_index(inplace=True)
        return ts_df
    except Exception as e:
        print(f"[FAIL] Error in time_series_analysis: {e}")
        return df


def create_visualizations(df: pd.DataFrame) -> None:
    """Create and save visualizations to the output directory."""
    try:
        print("\n" + "=" * 60)
        print("STEP 7: CREATE VISUALIZATIONS")
        print("=" * 60)

        # Ensure Date is index
        plot_df: pd.DataFrame = df.set_index("Date")

        # 1. Yield by Region - Box plot
        plt.figure(figsize=(10, 6))
        region_groups: list = [df[df["Region"] == r]["Yield_tons_per_ha"].values for r in df["Region"].cat.categories]
        plt.boxplot(region_groups, labels=df["Region"].cat.categories, patch_artist=True)
        plt.title("Yield Distribution by Region", fontsize=14)
        plt.xlabel("Region")
        plt.ylabel("Yield (tons/ha)")
        plt.grid(True, alpha=0.3, axis="y")
        plt.tight_layout()
        plt.savefig(DATA_DIR / "yield_by_region_boxplot.png")
        plt.close()
        print("  Saved: yield_by_region_boxplot.png")

        # 2. Monthly yield trend
        monthly_yield: pd.Series = plot_df["Yield_tons_per_ha"].resample("ME").mean()
        plt.figure(figsize=(12, 5))
        plt.plot(monthly_yield.index, monthly_yield.values, marker="o", linestyle="-", color="green")
        plt.title("Monthly Average Yield Trend", fontsize=14)
        plt.xlabel("Date")
        plt.ylabel("Yield (tons/ha)")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(DATA_DIR / "monthly_yield_trend.png")
        plt.close()
        print("  Saved: monthly_yield_trend.png")

        # 3. Temperature vs Yield scatter
        plt.figure(figsize=(10, 6))
        colors: Dict[str, str] = {"Maize": "gold", "Wheat": "sandybrown", "Rice": "lightblue", "Soybean": "lightgreen"}
        for crop, color in colors.items():
            subset: pd.DataFrame = df[df["Crop_Type"] == crop]
            plt.scatter(subset["Temperature_C"], subset["Yield_tons_per_ha"],
                       c=color, label=crop, alpha=0.5, s=20)
        plt.title("Temperature vs Yield by Crop Type", fontsize=14)
        plt.xlabel("Temperature (°C)")
        plt.ylabel("Yield (tons/ha)")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(DATA_DIR / "temp_vs_yield_scatter.png")
        plt.close()
        print("  Saved: temp_vs_yield_scatter.png")

        # 4. Rainfall histogram
        plt.figure(figsize=(10, 6))
        plt.hist(df["Rainfall_mm"], bins=30, color="steelblue", edgecolor="black", alpha=0.7)
        plt.title("Rainfall Distribution", fontsize=14)
        plt.xlabel("Rainfall (mm)")
        plt.ylabel("Frequency")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(DATA_DIR / "rainfall_histogram.png")
        plt.close()
        print("  Saved: rainfall_histogram.png")

        # 5. Crop type pie chart
        crop_counts: pd.Series = df["Crop_Type"].value_counts()
        plt.figure(figsize=(8, 8))
        plt.pie(crop_counts.values, labels=crop_counts.index, autopct="%1.1f%%",
                shadow=True, startangle=140)
        plt.title("Crop Type Distribution", fontsize=14)
        plt.axis("equal")
        plt.tight_layout()
        plt.savefig(DATA_DIR / "crop_type_pie.png")
        plt.close()
        print("  Saved: crop_type_pie.png")

        print("[PASS] All visualizations created.")
    except Exception as e:
        print(f"[FAIL] Error in create_visualizations: {e}")
        plt.close("all")


def generate_summary(df: pd.DataFrame, insights: Dict[str, Any]) -> str:
    """Generate a textual summary of all findings."""
    try:
        print("\n" + "=" * 60)
        print("STEP 8: GENERATE SUMMARY")
        print("=" * 60)

        lines: list = [
            "=" * 60,
            "CAPSTONE PROJECT SUMMARY",
            "=" * 60,
            f"Dataset: {df.shape[0]} records from {df['Date'].min().date()} to {df['Date'].max().date()}",
            f"Regions: {', '.join(df['Region'].cat.categories.tolist())}",
            f"Crops: {', '.join(df['Crop_Type'].cat.categories.tolist())}",
            "",
            "Key Findings:",
        ]

        if "yield_by_region" in insights:
            best_region: str = str(insights["yield_by_region"]["mean"].idxmax())
            lines.append(f"  - Best performing region: {best_region}")

        if "yield_by_crop" in insights:
            best_crop: str = str(insights["yield_by_crop"]["mean"].idxmax())
            lines.append(f"  - Best performing crop: {best_crop}")

        if "yield_correlation" in insights:
            top_corr: str = str(insights["yield_correlation"].index[0])
            lines.append(f"  - Strongest positive correlate with yield: {top_corr}")

        lines.append(f"  - Average yield: {df['Yield_tons_per_ha'].mean():.2f} tons/ha")
        lines.append(f"  - Average temperature: {df['Temperature_C'].mean():.1f}°C")
        lines.append(f"  - Average rainfall: {df['Rainfall_mm'].mean():.1f} mm")
        lines.append("")
        lines.append("Visualizations saved in the book/ directory.")
        lines.append("=" * 60)

        summary: str = "\n".join(lines)
        print(summary)

        # Save summary to file
        summary_path: Path = DATA_DIR / "summary_report.txt"
        with open(summary_path, "w") as f:
            f.write(summary)
        print(f"\nSummary saved to: {summary_path}")

        return summary
    except Exception as e:
        print(f"[FAIL] Error in generate_summary: {e}")
        return ""


def export_results(df: pd.DataFrame) -> None:
    """Export cleaned and processed data to CSV."""
    try:
        print("\n" + "=" * 60)
        print("STEP 9: EXPORT RESULTS")
        print("=" * 60)

        csv_path: Path = DATA_DIR / "cleaned_climate_agriculture_data.csv"
        df.to_csv(csv_path, index=False)
        print(f"Cleaned data exported to: {csv_path}")

        csv_path2: Path = DATA_DIR / "feature_engineered_data.csv"
        df.to_csv(csv_path2, index=False)
        print(f"Feature-engineered data exported to: {csv_path2}")

        print("[PASS] export_results completed.")
    except Exception as e:
        print(f"[FAIL] Error in export_results: {e}")


def main() -> None:
    """Run the full capstone project pipeline."""
    print("=" * 60)
    print("MODULE 16: CAPSTONE PROJECT")
    print("CLIMATE & AGRICULTURE DATA ANALYSIS PIPELINE")
    print("=" * 60)

    ensure_dir()

    raw: pd.DataFrame = load_data()
    if raw.empty:
        print("[FAIL] No data loaded. Exiting.")
        return

    inspect_data(raw)

    clean: pd.DataFrame = clean_data(raw)
    if clean.empty:
        print("[FAIL] Data cleaning failed. Exiting.")
        return

    insights: Dict[str, Any] = exploratory_analysis(clean)

    featured: pd.DataFrame = feature_engineering(clean)

    ts_result: pd.DataFrame = time_series_analysis(clean)

    create_visualizations(clean)

    summary: str = generate_summary(clean, insights)

    export_results(featured)

    print("\n" + "=" * 60)
    print("CAPSTONE PROJECT COMPLETE")
    print("All outputs saved to the book/ directory.")
    print("=" * 60)


if __name__ == "__main__":
    main()
