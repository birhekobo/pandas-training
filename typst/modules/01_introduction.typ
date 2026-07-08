// ============================================================
// Chapter 1 — Introduction to Pandas
// ============================================================

#import "../common.typ": *

= Introduction to Pandas

== What is Pandas?

Pandas is an open-source Python library providing high-performance, easy-to-use data structures and data analysis tools. It was created in 2008 by Wes McKinney while working at AQR Capital Management, and it has since become the de-facto standard for tabular data manipulation in Python.

The name "pandas" derives from "panel data", an econometrics term for multi-dimensional structured data. It also pays homage to the "Python Data Analysis Library".

At its heart, pandas offers two core data structures:

- #ic("Series") — a one-dimensional labelled array capable of holding any data type
- #ic("DataFrame") — a two-dimensional tabular structure with labelled axes (rows and columns)

These structures are built on top of NumPy arrays, which means they are fast, memory-efficient, and benefit from the extensive NumPy ecosystem.

== Why Pandas?

#tip[Why choose pandas over raw Python or Excel?]

Let's consider a common task: calculating the average value of a column grouped by some category.

*In raw Python:*
#codeblock[
```python
data = [
    {"city": "London", "temp": 15},
    {"city": "Paris", "temp": 18},
    {"city": "London", "temp": 12},
    {"city": "Paris", "temp": 20},
]
groups = {}
for row in data:
    groups.setdefault(row["city"], []).append(row["temp"])
averages = {k: sum(v)/len(v) for k, v in groups.items()}
print(averages)
```
]

*With pandas:*
#codeblock[
```python
import pandas as pd
df = pd.DataFrame(data)
print(df.groupby("city")["temp"].mean())
```
]

The pandas version is shorter, more readable, and runs faster on real-world data.

#note[Pandas is built on NumPy. If you are not familiar with NumPy, see the Python refresher in Chapter 2.]

== Key Capabilities

| Capability | Description |
|---|----|
| File I/O | Read/write CSV, Excel, JSON, Parquet, Feather, SQL, HTML, HDF5, and more |
| Data cleaning | Handle missing values, duplicates, outliers, type conversion |
| Filtering / selection | Intuitive label-based and position-based indexing |
| Transformations | Apply functions, map values, replace, binning |
| Aggregation | Group-by, pivot tables, cross-tabulations |
| Merging / joining | SQL-style joins, concatenation, merging on indexes |
| Time-series | Date ranges, resampling, rolling windows, lagging |
| Visualization | Integration with matplotlib for quick plotting |

== Installing Pandas

Pandas can be installed via pip, conda, or mamba:

#codeblock[
```python
# Using pip
pip install pandas

# Using conda
conda install pandas

# Using conda with specific channel
conda install -c conda-forge pandas

# Install optional dependencies
pip install pandas[excel, parquet, plot, output]
```
]

Check your installation:
#codeblock[
```python
import pandas as pd
print(pd.__version__)   # should be >= 2.0
print(pd.show_versions())
```
]

#warning[Always use a virtual environment. Never install pandas system-wide with pip. Use `python -m venv venv` to create an isolated environment.]

== Verifying Your Setup

Create a small test script:
#codeblock[
```python
import pandas as pd
import numpy as np

# Create a simple DataFrame
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "salary": [50000, 60000, 70000],
})

print(df)
print(f"\\nAverage age: {df['age'].mean()}")
print(f"Max salary: {df['salary'].max()}")
```
]

Run it:
#codeblock[
```python
$ python test_pandas.py
      name  age  salary
0    Alice   25   50000
1      Bob   30   60000
2  Charlie   35   70000

Average age: 30.0
Max salary: 70000
```
]

== The Pandas Ecosystem

Pandas works seamlessly with many other Python libraries:

- *NumPy* — Foundation for all array operations
- *Matplotlib / Seaborn* — Plotting
- *Scikit-learn* — Machine learning
- *SciPy* — Scientific computing
- *Jupyter* — Interactive notebooks
- *SQLAlchemy* — Database connectivity
- *Dash / Streamlit* — Dashboard building

Throughout this book we will touch on each of these.

== Quick Tour

Let's end this chapter with a quick tour of what's possible after just the first few weeks:

#codeblock[
```python
import pandas as pd
import numpy as np

# 1. Read a CSV
df = pd.read_csv("sales.csv")

# 2. Inspect
print(df.head())
print(df.info())
print(df.describe())

# 3. Clean
df.dropna(inplace=True)
df["date"] = pd.to_datetime(df["date"])

# 4. Analyse
monthly = df.set_index("date").resample("ME")["revenue"].sum()
print(monthly)

# 5. Visualise
monthly.plot(title="Monthly Revenue")
import matplotlib.pyplot as plt
plt.show()
```
]

Throughout the rest of this book you will learn each of these steps in depth. By the end of the 40 days you will be able to build complex analysis pipelines like this from memory.

== Summary

- Pandas is the leading Python library for data manipulation.
- Its two primary data structures are #ic("Series") (1D) and #ic("DataFrame") (2D).
- Installation is a single pip / conda command.
- The ecosystem includes NumPy, Matplotlib, Scikit-learn, and more.
- We will build skills step-by-step, one chapter at a time.

== Exercises

1. Install pandas in a fresh virtual environment. Verify with #ic("pd.__version__").
2. Create a DataFrame from a dictionary with 5 rows and 3 columns of your choice.
3. Use #ic("df.info()") and #ic("df.describe()") to inspect it.
4. Compute the mean of one column grouped by another.
5. Save your DataFrame to CSV with #ic("df.to_csv('test.csv', index=False)") and re-read it.
