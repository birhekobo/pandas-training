# Module 14 Assignment: Real-World Pandas Project

**Objective**: Apply all Pandas skills learned throughout the course to complete an end-to-end data analysis project.

---

## Instructions

Choose **one** of the following project options. Complete a full analysis and submit all deliverables listed at the bottom of this document.

---

## Project Options

### Option A: Global Climate Trend Analysis

Analyze a multi-decade climate dataset (monthly temperature anomalies for 50+ countries).

**Requirements:**
- Load and combine data from CSV files located in the `datasets/` directory.
- Reshape from wide to long format using `pd.melt()` and/or `pd.wide_to_long()`.
- Perform time series decomposition on the global average temperature.
- Group by continent and decade to find the fastest-warming regions.
- Create a pivot table of temperature anomalies by year × continent.
- Generate at least **3 visualizations**:
  1. Global temperature anomaly time series with trend line.
  2. Heatmap of temperature anomalies by year and continent.
  3. Bar chart comparing warming rates across continents.

---

### Option B: Remote Sensing Land Cover Change

Analyze land cover classification data for a region over multiple years.

**Requirements:**
- Load classified raster summary data (pixel counts per class per year).
- Calculate proportional change and transition matrices.
- Identify the most dynamic land cover classes.
- Create at least **3 visualizations**:
  1. Stacked area chart of land cover proportions over time.
  2. Bar chart showing net change per class (gain/loss).
  3. Sankey or alluvial diagram showing transitions between two time periods (optional: chord diagram).
- Compute annual rate of change for forest cover.

---

### Option C: Agricultural Yield and Climate Impact

Analyze crop yield data alongside climate variables.

**Requirements:**
- Load crop yield CSV and climate CSV (precipitation, temperature, NDVI).
- Merge on `region` and `year`.
- Calculate correlation between yield and each climate variable.
- Build a simple linear regression model using `scipy.stats.linregress` or `sklearn`.
- Create at least **3 visualizations**:
  1. Yield trend over time (line plot).
  2. Scatter plot: yield vs. a climate variable with regression line.
  3. Correlation heatmap between all numeric variables.
- Report the regression coefficient and R² value.

---

### Option D: Custom Project (Instructor-Approved)

Choose your own dataset and analysis question (must be pre-approved).

**Requirements:**
- Must involve real-world data with at least 1000 rows and 8 columns.
- Must include at least two of the following: grouping, aggregation, time series, merging.
- Create at least **3 visualizations**.
- Provide clear research question and conclusions.

---

## Deliverables

For all project options, submit the following:

### 1. Python Script (`assignment_module14.py`)
- Well-structured code with functions and/or classes.
- Type hints for all function parameters and return values.
- Docstrings explaining each function's purpose.
- Clear comments throughout.
- Use of `if __name__ == '__main__':` guard.

### 2. Summary Report (`project_summary.md`)
- **Introduction**: 2–3 sentences on the research question or objective.
- **Data**: Source, size, key variables.
- **Methodology**: Brief description of the approach.
- **Key Findings**: Bulleted list of 3–5 major findings.
- **Visualizations**: Description and interpretation of each figure.
- **Conclusion**: 2–3 sentences summarizing the overall result.

### 3. Visualizations
- At least 3 high-quality PNG figures.
- Each figure must have:
  - Descriptive title
  - Labeled axes
  - Legend (where applicable)
  - Proper color scheme

### 4. Data Files
- If using a custom or external dataset, include the CSV (or loading script).
- If the dataset is too large, include a sample and a script to download the full data.

---

## Code Quality Standards

```python
from typing import Optional
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def load_and_clean_data(filepath: str) -> pd.DataFrame:
    \"\"\"Load and perform initial cleaning of the dataset.\"\"\"
    df = pd.read_csv(filepath)
    ...
    return df

def compute_summary_statistics(df: pd.DataFrame) -> pd.DataFrame:
    \"\"\"Compute grouped summary statistics.\"\"\"
    ...
    return summary

def create_visualizations(df: pd.DataFrame, output_dir: str) -> None:
    \"\"\"Generate and save all figures.\"\"\"
    ...
    plt.savefig(f'{output_dir}/figure1.png')

if __name__ == '__main__':
    data = load_and_clean_data('data.csv')
    summary = compute_summary_statistics(data)
    create_visualizations(data, 'figures/')
```

---

## Submission Instructions

1. Commit all deliverables to your course repository:
   ```
   assignments/
     assignment_module14.py
     project_summary.md
   figures/
     figure1.png
     figure2.png
     figure3.png
   data/
     (dataset files if applicable)
   ```
2. Push to GitHub.
3. Submit the repository URL to your instructor.
4. Deadline: As specified by your instructor.
