// ============================================================
// Back Matter — Appendix, References, Glossary, Index
// ============================================================

#import "../common.typ": *

#pagebreak()

#align(center)[
  #text(size: 18pt, fill: primary-color, weight: "bold")[
    Appendix A — Pandas Cheat Sheet
  ]
]

#v(0.5cm)

=== Importing

#codeblock[
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```
]

=== Creating Data

#codeblock[
```python
pd.Series([1, 2, 3])
pd.DataFrame({"col": [1, 2]})
pd.DataFrame(np.random.randn(100, 5), columns=list("ABCDE"))
pd.date_range("2026-01-01", periods=100, freq="D")
pd.read_csv("file.csv")
pd.read_excel("file.xlsx", sheet_name="Sheet1")
```
]

=== Viewing/Inspecting

#codeblock[
```python
df.head(10)
df.tail(5)
df.sample(5)
df.info()
df.describe()
df.describe(include="all")
df.columns
df.index
df.dtypes
df.shape
df.memory_usage(deep=True)
df["col"].value_counts()
df["col"].unique()
df["col"].nunique()
df.isna().sum()
```
]

=== Selection

#codeblock[
```python
df["col"]                # column → Series
df[["a", "b"]]           # multiple columns
df.loc[0]                # row by label
df.loc[0:5]              # rows by label slice (inclusive)
df.iloc[0]               # row by position
df.iloc[0:5]             # rows by position (exclusive)
df.at[0, "col"]          # fast scalar by label
df.iat[0, 0]             # fast scalar by position
df[df["col"] > 5]        # boolean indexing
df.query("col > 5")      # query string
```
]

=== Dropping / Removing

#codeblock[
```python
df.drop(columns=["col"])
df.drop(index=[0, 1])
df.dropna()
df.dropna(subset=["col"])
df.drop_duplicates()
df.drop_duplicates(subset=["col"])
```
]

=== Sorting / Renaming

#codeblock[
```python
df.sort_values("col")
df.sort_values(["a", "b"], ascending=[True, False])
df.sort_index()
df.reset_index(drop=True)
df.set_index("col")
df.rename(columns={"old": "new"})
```
]

=== Apply / Transform

#codeblock[
```python
df["col"].apply(lambda x: x * 2)
df["col"].map({"A": 1, "B": 2})
df["col"].replace({"old": "new"})
df.assign(new_col=lambda x: x["a"] * x["b"])
df.groupby("cat")["val"].transform("mean")
```
]

=== Grouping / Aggregation

#codeblock[
```python
df.groupby("cat")["val"].sum()
df.groupby("cat")["val"].agg(["sum", "mean", "count"])
df.groupby("cat").agg(new=("val", "sum"))
pd.pivot_table(df, values="val", index="cat", columns="year")
pd.crosstab(df["cat"], df["region"])
```
]

=== Merge / Join

#codeblock[
```python
pd.concat([df1, df2])
pd.concat([df1, df2], axis=1)
pd.merge(left, right, on="key")
pd.merge(left, right, on="key", how="left")
left.join(right)
```
]

=== Time Series

#codeblock[
```python
pd.to_datetime(df["date"])
df.set_index("date").sort_index()
df.loc["2026-01":"2026-06"]
df.resample("ME").sum()
df.shift(1)
df.pct_change()
df.diff()
df.rolling(7).mean()
df.expanding().sum()
```
]

=== Export

#codeblock[
```python
df.to_csv("file.csv", index=False)
df.to_excel("file.xlsx", sheet_name="Data", index=False)
df.to_parquet("file.parquet", index=False)
df.to_json("file.json", orient="records")
```
]

#pagebreak()

#align(center)[
  #text(size: 18pt, fill: primary-color, weight: "bold")[
    Appendix B — Common Errors and Solutions
  ]
]

#v(0.5cm)

=== SettingWithCopyWarning

*Cause:* Chained assignment on a view vs copy.
*Fix:*
#codeblock[
```python
# Instead of:
df[df["a"] > 0]["b"] = 1

# Use:
df.loc[df["a"] > 0, "b"] = 1
# Or copy explicitly:
subset = df[df["a"] > 0].copy()
subset["b"] = 1
```
]

=== PerformanceWarning

*Cause:* Inefficient operation on large DataFrame.
*Fix:* Use vectorised operations, downcast dtypes, or use #ic("pd.eval()").

=== KeyError

*Cause:* Column or index label does not exist.
*Fix:* Check spelling with #ic("df.columns.tolist()") or #ic("df.index").

=== ValueError: cannot reindex

*Cause:* Index mismatch between two DataFrames.
*Fix:* Ensure indexes are aligned or use #ic("pd.merge()") with the appropriate join type.

=== MemoryError

*Cause:* Dataset too large for available RAM.
*Fix:* Read in chunks, use downcasting, filter columns early, or use Dask.

#pagebreak()

#align(center)[
  #text(size: 18pt, fill: primary-color, weight: "bold")[
    References
  ]
]

#v(0.5cm)

#set par(first-line-indent: 0em)

1. Wes McKinney. *Python for Data Analysis*, 3rd Edition. O'Reilly Media, 2022.
2. Pandas Documentation. https://pandas.pydata.org/docs/
3. Jake VanderPlas. *Python Data Science Handbook*. O'Reilly Media, 2016.
4. NumPy Documentation. https://numpy.org/doc/
5. Matplotlib Documentation. https://matplotlib.org/stable/contents.html
6. Seaborn Documentation. https://seaborn.pydata.org/
7. Jupyter Documentation. https://jupyter.org/documentation
8. Hadley Wickham. "Tidy Data". *Journal of Statistical Software*, 2014.
9. Pandas API Reference. https://pandas.pydata.org/docs/reference/index.html
10. Wes McKinney. "Data Structures for Statistical Computing in Python". *Proceedings of the 9th Python in Science Conference (SciPy 2010)*.
11. ydata-profiling Documentation. https://docs.profiling.ydata.ai/
12. Dask Documentation. https://docs.dask.org/
13. SQLAlchemy Documentation. https://www.sqlalchemy.org/
14. Plotly Documentation. https://plotly.com/python/
15. TextBlob Documentation. https://textblob.readthedocs.io/

#pagebreak()

#align(center)[
  #text(size: 18pt, fill: primary-color, weight: "bold")[
    Glossary
  ]
]

#v(0.5cm)

#set par(first-line-indent: 0em)

*Aggregation* — Computing a summary statistic (sum, mean, count) over groups of data.

*Boolean Indexing* — Filtering rows using a boolean condition.

*Categorical Data* — A pandas data type for variables with a fixed, limited set of possible values.

*Chained Assignment* — Using two or more indexing operations in sequence to assign values (e.g., #ic("df[df['a'] > 0]['b'] = 1")). This is discouraged because it may operate on a copy rather than a view.

*Cohort Analysis* — Tracking groups of users (cohorts) over time to measure retention and behaviour.

*Cross-Tabulation* — A frequency table showing the relationship between two or more categorical variables.

*DataFrame* — A 2-dimensional labelled data structure with columns of potentially different types.

*DatetimeIndex* — An index composed of datetime objects, enabling time-series operations.

*Downcasting* — Converting numeric columns to smaller-dtype equivalents to save memory.

*DType* — Short for "data type", describing the type of values in a column (e.g., #ic("int64"), #ic("float64"), #ic("object")).

*EWMA* — Exponentially Weighted Moving Average, a smoothing technique that gives more weight to recent observations.

*GroupBy* — A pandas operation that splits data into groups, applies a function, and combines the results.

*IQR* — Interquartile Range, the range between the 25th and 75th percentiles, used for outlier detection.

*JSON Normalize* — Flattening nested JSON objects into a flat table.

*MultiIndex* — A hierarchical index with multiple levels.

*NaN* — Not a Number, pandas' representation of missing numeric data.

*Pivot Table* — A data summarisation tool that groups, aggregates, and reshapes data.

*Query* — A pandas method that filters rows using a SQL-like expression string.

*Resampling* — Changing the frequency of a time series (e.g., daily → monthly).

*RFM Analysis* — Recency, Frequency, Monetary value analysis for customer segmentation.

*Series* — A 1-dimensional labelled array capable of holding any data type.

*Vectorisation* — Operating on entire arrays at once rather than looping element-by-element, providing significant performance gains.

#pagebreak()

#align(center)[
  #text(size: 18pt, fill: primary-color, weight: "bold")[
    Index
  ]
]

#v(0.5cm)

- `.agg()` — Chapter 9
- `.apply()` — Chapter 8
- `.assign()` — Chapter 8
- `.copy()` — Chapter 4
- `.dropna()` — Chapter 7
- `.fillna()` — Chapter 7
- `.groupby()` — Chapter 9
- `.iloc` / `.loc` — Chapter 4
- `.merge()` — Chapter 10
- `.melt()` — Chapter 8
- `.pipe()` — Chapter 8
- `.pivot_table()` — Chapter 9
- `.query()` — Chapter 8
- `.resample()` — Chapter 11
- `.rolling()` — Chapters 9, 11
- `.str` accessor — Chapter 13
- `.to_csv()` — Chapter 5
- `.to_datetime()` — Chapter 7, 11
- `.transform()` — Chapters 8, 9
- Aggregation — Chapter 9
- Boolean indexing — Chapter 4
- Capstone project — Chapter 16
- Categorical data — Chapter 13
- Cleaning data — Chapter 7
- Concatenation — Chapter 10
- Cover page — Front matter
- Cross-tabulation — Chapter 9
- Custom accessor — Chapter 13
- Data inspection — Chapter 6
- Data types — Chapter 4
- DataFrame — Chapter 4
- Date/time — Chapter 11
- Duplicates — Chapter 7
- Exercises — Chapter 15
- Exporting data — Chapter 5
- Figures — throughout
- GroupBy — Chapter 9
- Index — Chapter 4
- Installation — Chapter 1
- Jupyter — Chapter 3
- Matplotlib — Chapter 12
- Memory optimisation — Chapter 6, 13
- Merging — Chapter 10
- Missing values — Chapter 7
- MultiIndex — Chapter 13
- NumPy — Chapter 2
- Outliers — Chapter 7
- Pandas overview — Chapter 1
- Parquet — Chapter 5
- Performance — Chapter 13
- Pivot tables — Chapter 9
- Projects — Chapter 14
- Python refresher — Chapter 2
- Reading data — Chapter 5
- Resampling — Chapter 11
- Rolling windows — Chapter 11
- Seaborn — Chapter 12
- Series — Chapter 4
- Sorting — Chapter 8
- String methods — Chapter 13
- Styler API — Chapter 13
- Syntax highlighting — throughout
- Table of contents — Front matter
- Time series — Chapter 11
- Transform — Chapter 8
- Visualisation — Chapter 12
- Writing data — Chapter 5

#pagebreak()
