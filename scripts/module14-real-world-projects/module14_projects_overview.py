"""
Module 14: Real-World Project Overviews
=========================================
Demonstrates 8 mini real-world projects using Pandas:
Sales Dashboard, COVID-19, Climate, Agriculture, Remote Sensing,
Water Resources, Land Cover, and Population Analysis.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any


def project1_sales_dashboard() -> None:
    """Sales dashboard with products, regions, and time trends."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 1: SALES DASHBOARD")
        print("=" * 60)
        np.random.seed(1)
        df: pd.DataFrame = pd.DataFrame({
            "Date": pd.date_range("2024-01-01", periods=365, freq="D"),
            "Product": np.random.choice(["Laptop", "Phone", "Tablet", "Watch"], 365),
            "Region": np.random.choice(["US", "EU", "Asia", "Other"], 365),
            "Sales": np.random.randint(100, 1000, 365),
            "Quantity": np.random.randint(1, 20, 365),
        })
        print(f"Dataset: {df.shape[0]} transactions")

        monthly: pd.DataFrame = df.set_index("Date").resample("ME").agg(
            Total_Sales=("Sales", "sum"),
            Avg_Quantity=("Quantity", "mean")
        ).round(1)
        print("Monthly summary:")
        print(monthly.head(6))

        top_products: pd.DataFrame = df.groupby("Product").agg(
            Total_Sales=("Sales", "sum"),
            Total_Qty=("Quantity", "sum")
        ).sort_values("Total_Sales", ascending=False)
        print("\nTop products:")
        print(top_products)
        print("[PASS] project1_sales_dashboard completed.")
    except Exception as e:
        print(f"[FAIL] Error in project1_sales_dashboard: {e}")


def project2_covid19_analysis() -> None:
    """Simulated COVID-19 case and death trend analysis."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 2: COVID-19 ANALYSIS")
        print("=" * 60)
        np.random.seed(2)
        dates: pd.DatetimeIndex = pd.date_range("2020-03-01", periods=200, freq="D")
        df: pd.DataFrame = pd.DataFrame({
            "Date": dates,
            "Country": np.random.choice(["USA", "India", "Brazil", "UK"], 200),
            "Cases": np.random.poisson(500, 200),
            "Deaths": np.random.poisson(20, 200),
            "Recovered": np.random.poisson(400, 200),
        })
        print(f"Dataset: {df.shape[0]} records")

        daily: pd.DataFrame = df.groupby("Date").agg(
            Total_Cases=("Cases", "sum"),
            Total_Deaths=("Deaths", "sum")
        )
        print("Daily totals (first 10 days):")
        print(daily.head(10))

        by_country: pd.DataFrame = df.groupby("Country").agg(
            Total_Cases=("Cases", "sum"),
            Total_Deaths=("Deaths", "sum")
        )
        by_country["Death_Rate"] = (by_country["Total_Deaths"] / by_country["Total_Cases"] * 100).round(2)
        print("\nBy country analysis:")
        print(by_country)
        print("[PASS] project2_covid19_analysis completed.")
    except Exception as e:
        print(f"[FAIL] Error in project2_covid19_analysis: {e}")


def project3_climate_analysis() -> None:
    """Climate data analysis with temperature and precipitation."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 3: CLIMATE ANALYSIS")
        print("=" * 60)
        np.random.seed(3)
        df: pd.DataFrame = pd.DataFrame({
            "Date": pd.date_range("2010-01-01", periods=365 * 5, freq="D"),
            "Station": np.random.choice(["Station_A", "Station_B", "Station_C"], 365 * 5),
            "Temp": np.random.normal(25, 8, 365 * 5),
            "Precip": np.random.exponential(3, 365 * 5),
            "Humidity": np.random.uniform(30, 95, 365 * 5),
        })
        print(f"Dataset: {df.shape[0]} daily records (5 years)")

        monthly: pd.DataFrame = df.set_index("Date").groupby("Station").resample("ME").agg(
            Avg_Temp=("Temp", "mean"),
            Total_Precip=("Precip", "sum"),
            Avg_Humidity=("Humidity", "mean")
        ).round(1)
        print("Monthly climate summary (first 10 rows):")
        print(monthly.head(10))

        annual: pd.DataFrame = df.set_index("Date").resample("YE").agg(
            Avg_Temp=("Temp", "mean"),
            Total_Precip=("Precip", "sum")
        ).round(1)
        print("\nAnnual averages:")
        print(annual)
        print("[PASS] project3_climate_analysis completed.")
    except Exception as e:
        print(f"[FAIL] Error in project3_climate_analysis: {e}")


def project4_agriculture_analysis() -> None:
    """Agriculture data with crop yields and weather factors."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 4: AGRICULTURE ANALYSIS")
        print("=" * 60)
        np.random.seed(4)
        df: pd.DataFrame = pd.DataFrame({
            "Year": np.repeat(range(2015, 2025), 4),
            "Season": np.tile(["Spring", "Summer", "Fall", "Winter"], 10),
            "Crop": np.random.choice(["Maize", "Wheat", "Rice", "Soy"], 40),
            "Yield_ton": np.random.uniform(2, 8, 40).round(1),
            "Rainfall_mm": np.random.uniform(200, 800, 40).round(0),
            "Fertilizer_kg": np.random.uniform(50, 200, 40).round(0),
        })
        print(f"Dataset: {df.shape[0]} seasonal records")

        yearly: pd.DataFrame = df.groupby("Year").agg(
            Avg_Yield=("Yield_ton", "mean"),
            Total_Rainfall=("Rainfall_mm", "sum")
        ).round(1)
        print("Yearly averages:")
        print(yearly)

        crop_stats: pd.DataFrame = df.groupby("Crop").agg(
            Avg_Yield=("Yield_ton", "mean"),
            Max_Yield=("Yield_ton", "max"),
            Avg_Fertilizer=("Fertilizer_kg", "mean")
        ).round(1)
        print("\nCrop statistics:")
        print(crop_stats)
        print("[PASS] project4_agriculture_analysis completed.")
    except Exception as e:
        print(f"[FAIL] Error in project4_agriculture_analysis: {e}")


def project5_remote_sensing() -> None:
    """Remote sensing NDVI time series analysis."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 5: REMOTE SENSING ANALYSIS")
        print("=" * 60)
        np.random.seed(5)
        dates: pd.DatetimeIndex = pd.date_range("2022-01-01", periods=24, freq="ME")
        df: pd.DataFrame = pd.DataFrame({
            "Date": np.repeat(dates, 10),
            "Pixel_ID": np.tile(range(1, 11), 24),
            "NDVI": np.random.uniform(0.1, 0.9, 240).round(3),
            "EVI": np.random.uniform(0.05, 0.8, 240).round(3),
            "LandCover": np.random.choice(["Forest", "Cropland", "Urban", "Water"], 240),
        })
        print(f"Dataset: {df.shape[0]} pixel-month observations")

        monthly_ndvi: pd.DataFrame = df.groupby("Date")["NDVI"].agg(["mean", "std", "min", "max"]).round(3)
        print("Monthly NDVI statistics:")
        print(monthly_ndvi)

        lc_ndvi: pd.DataFrame = df.groupby("LandCover")["NDVI"].mean().round(3)
        print("\nMean NDVI by land cover:")
        print(lc_ndvi)
        print("[PASS] project5_remote_sensing completed.")
    except Exception as e:
        print(f"[FAIL] Error in project5_remote_sensing: {e}")


def project6_water_resources() -> None:
    """Water resources analysis with river flow and quality."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 6: WATER RESOURCES ANALYSIS")
        print("=" * 60)
        np.random.seed(6)
        df: pd.DataFrame = pd.DataFrame({
            "Date": pd.date_range("2018-01-01", periods=365 * 3, freq="D"),
            "Station": np.random.choice(["Gauge_A", "Gauge_B", "Gauge_C"], 365 * 3),
            "Flow_m3s": np.random.exponential(50, 365 * 3).round(1),
            "pH": np.random.uniform(6.5, 8.5, 365 * 3).round(2),
            "Turbidity_NTU": np.random.exponential(5, 365 * 3).round(1),
        })
        print(f"Dataset: {df.shape[0]} daily readings (3 years)")

        monthly_flow: pd.DataFrame = df.set_index("Date").resample("ME").agg(
            Avg_Flow=("Flow_m3s", "mean"),
            Max_Flow=("Flow_m3s", "max"),
            Avg_pH=("pH", "mean"),
            Avg_Turbidity=("Turbidity_NTU", "mean")
        ).round(1)
        print("Monthly water quality summary (first 6):")
        print(monthly_flow.head(6))

        station_stats: pd.DataFrame = df.groupby("Station").agg(
            Mean_Flow=("Flow_m3s", "mean"),
            Mean_pH=("pH", "mean"),
            Mean_Turbidity=("Turbidity_NTU", "mean")
        ).round(2)
        print("\nStation averages:")
        print(station_stats)
        print("[PASS] project6_water_resources completed.")
    except Exception as e:
        print(f"[FAIL] Error in project6_water_resources: {e}")


def project7_land_cover() -> None:
    """Land cover change detection analysis."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 7: LAND COVER CHANGE DETECTION")
        print("=" * 60)
        np.random.seed(7)
        df: pd.DataFrame = pd.DataFrame({
            "Year": np.repeat([2000, 2005, 2010, 2015, 2020], 100),
            "Pixel_ID": np.tile(range(1, 101), 5),
            "Class": np.random.choice(
                ["Forest", "Cropland", "Urban", "Water", "Barren"],
                500, p=[0.3, 0.3, 0.15, 0.15, 0.1]
            ),
            "Area_ha": np.random.uniform(0.5, 5, 500).round(2),
        })
        print(f"Dataset: {df.shape[0]} pixel observations across 5 years")

        change_matrix: pd.DataFrame = pd.crosstab(df["Year"], df["Class"])
        print("Land cover distribution by year:")
        print(change_matrix)

        yearly_area: pd.DataFrame = df.groupby(["Year", "Class"])["Area_ha"].sum().round(1)
        print("\nTotal area (ha) by year and class:")
        print(yearly_area)
        print("[PASS] project7_land_cover completed.")
    except Exception as e:
        print(f"[FAIL] Error in project7_land_cover: {e}")


def project8_population_analysis() -> None:
    """Population demographic analysis."""
    try:
        print("\n" + "=" * 60)
        print("PROJECT 8: POPULATION ANALYSIS")
        print("=" * 60)
        np.random.seed(8)
        df: pd.DataFrame = pd.DataFrame({
            "City": np.random.choice(
                ["Mumbai", "Delhi", "Shanghai", "Tokyo", "NYC", "Cairo", "London", "Paris"],
                500
            ),
            "Year": np.random.randint(2000, 2025, 500),
            "Population": np.random.randint(100000, 10000000, 500),
            "Area_km2": np.random.uniform(100, 2000, 500).round(1),
            "Density": np.random.randint(1000, 20000, 500),
        })
        df["Growth_Rate"] = np.random.uniform(-1, 5, 500).round(2)
        print(f"Dataset: {df.shape[0]} city-year records")

        city_stats: pd.DataFrame = df.groupby("City").agg(
            Avg_Pop=("Population", "mean"),
            Max_Pop=("Population", "max"),
            Avg_Density=("Density", "mean"),
            Avg_Growth=("Growth_Rate", "mean")
        ).round(0).sort_values("Avg_Pop", ascending=False)
        print("City population statistics:")
        print(city_stats)

        yearly_trend: pd.DataFrame = df.groupby("Year").agg(
            Total_Pop=("Population", "sum"),
            Avg_Density=("Density", "mean")
        ).round(0)
        print("\nYearly population trends:")
        print(yearly_trend)
        print("[PASS] project8_population_analysis completed.")
    except Exception as e:
        print(f"[FAIL] Error in project8_population_analysis: {e}")


def main() -> None:
    """Run all 8 mini project demonstrations."""
    print("=" * 60)
    print("MODULE 14: REAL-WORLD PROJECT OVERVIEWS")
    print("=" * 60)

    project1_sales_dashboard()
    project2_covid19_analysis()
    project3_climate_analysis()
    project4_agriculture_analysis()
    project5_remote_sensing()
    project6_water_resources()
    project7_land_cover()
    project8_population_analysis()

    print("\n" + "=" * 60)
    print("MODULE 14 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
