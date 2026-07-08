# Module 16 Assignment: Capstone Project

**Objective:** Complete an end-to-end data analysis project integrating all Pandas skills from the course.

---

## Overview

You are a data analyst tasked with analyzing the impact of climate variables on agricultural yield across multiple regions. You will load, clean, explore, analyze, and visualize a real-world-inspired dataset.

---

## Dataset

Use the file `../datasets/agriculture/agriculture_data.csv` which contains:

- `region`: Geographical region
- `year`: Year of observation
- `crop`: Crop type (Maize, Wheat, Rice, Soybean)
- `yield_tons_per_ha`: Crop yield
- `temperature_c`: Average growing season temperature
- `precipitation_mm`: Total growing season precipitation
- `soil_quality`: Soil quality index (0–100)
- `fertilizer_kg`: Fertilizer applied per hectare
- `pesticide_use`: Whether pesticides were used (True/False)

---

## Part 1: Data Loading and Inspection (10 pts)

1. Load the dataset with proper data types.
2. Display shape, column names, dtypes, and summary statistics.
3. Check for missing values and display as percentage.
4. Display the first and last 5 rows.

## Part 2: Data Cleaning (15 pts)

1. Handle missing values (use appropriate strategies per column).
2. Remove duplicate rows if any.
3. Convert data types as needed (e.g., dates, categories).
4. Detect and handle outliers in yield and precipitation using IQR.
5. Document all cleaning steps in a log.

## Part 3: Exploratory Data Analysis (20 pts)

1. Compute summary statistics grouped by region and crop.
2. Find the top 5 highest-yielding region-crop combinations.
3. Compute correlation matrix of numeric columns.
4. Create a pivot table of mean yield by region and year.
5. Use `pd.crosstab()` to analyze region vs. pesticide_use.

## Part 4: Time Series Analysis (15 pts)

1. Set date index and sort.
2. Resample yield to yearly frequency.
3. Compute 3-year rolling average of yield.
4. Compute year-over-year percentage change.
5. Decompose the yield time series (if sufficient data).

## Part 5: Merging and Feature Engineering (15 pts)

Create additional features:

1. `yield_category`: Use `pd.cut()` to bin yield into Low, Medium, High.
2. `temp_anomaly`: Difference from mean temperature per region.
3. `fertilizer_efficiency`: Yield per kg of fertilizer.
4. If provided with a supplementary dataset, merge and enrich.

## Part 6: Visualization (15 pts)

Create and save at least **5** publication-quality figures:

1. Line plot: yield trend over time.
2. Bar chart: average yield by region.
3. Heatmap: correlation matrix.
4. Scatter plot: yield vs. temperature with regression line.
5. Box plot: yield distribution by crop type.

## Part 7: Summary and Insights (10 pts)

Print a summary report containing:

1. Key statistics (mean, median, std of yield).
2. Best and worst performing regions.
3. Correlation findings (which variable most affects yield?).
4. Recommendations for improving crop yield.

---

## Deliverables

1. `assignment_module16.py` — Complete Python script.
2. `capstone_report.md` — Summary report with findings and visualizations.
3. `figures/` — Directory containing all 5+ PNG figures.

---

## Submission Instructions

1. Commit all deliverables to your course repository.
2. Push to GitHub.
3. Submit the repository URL to your instructor.
4. Deadline: As specified by your instructor.
