// ============================================================
// Chapter 5 — Reading Data
// ============================================================

#import "../common.typ": *

= Reading Data

One of pandas' greatest strengths is its ability to read data from a dizzying variety of formats. This chapter covers the most common ones.

== CSV Files

Comma-separated values is the most widespread tabular format.

#codeblock[
```python
import pandas as pd

# Basic read
df = pd.read_csv("data.csv")

# Common parameters
df = pd.read_csv(
    "data.csv",
    sep=",",                # delimiter (could be "\\t", ";", "|")
    header=0,               # row to use for column names (None = no header)
    names=["a", "b", "c"],  # supply column names if no header
    index_col=0,            # use column 0 as row index
    usecols=["a", "c"],     # only read specific columns
    dtype={"a": str},       # force column types
    parse_dates=["date"],   # parse date columns
    na_values=["NA", "?", "-"],  # treat these as NaN
    skiprows=[0, 2],        # skip specific rows
    nrows=1000,             # only read first 1000 rows
    encoding="utf-8",       # encoding (try "latin1" or "cp1252")
)
```
]

=== Handling Common CSV Issues

#warning[Real-world CSV files are often messy. Here are the most common problems and how to fix them:]

#codeblock[
```python
# Problem: inconsistent quoting
df = pd.read_csv("messy.csv", quotechar='"', escapechar="\\\\")

# Problem: multiple delimiters (e.g., variable whitespace)
df = pd.read_csv("data.txt", sep="\\\\s+")

# Problem: comments in file
df = pd.read_csv("data.csv", comment="#")

# Problem: thousands separators
df = pd.read_csv("european.csv", thousands=".", decimal=",")

# Problem: no header row
df = pd.read_csv("no_header.csv", header=None, names=["x", "y", "z"])

# Problem: wrong number of columns (raises error)
df = pd.read_csv("ragged.csv", on_bad_lines="skip")  # or "warn" or "error" 
```
]

== Excel Files

Reading Excel workbooks (#ic(".xlsx"), #ic(".xls")) requires the #ic("openpyxl") or #ic("xlrd") engine:

#codeblock[
```python
# Single sheet
df = pd.read_excel("data.xlsx", sheet_name="Sheet1")

# All sheets
all_sheets = pd.read_excel("data.xlsx", sheet_name=None)
for name, df in all_sheets.items():
    print(f"Sheet: {name}, Shape: {df.shape}")

# Specific range
df = pd.read_excel(
    "data.xlsx",
    sheet_name="Sheet1",
    header=0,
    usecols="A:F",         # columns A through F
    skiprows=2,            # skip first 2 rows
    nrows=50,
)
```
]

#note[Install the Excel dependencies with #ic("pip install pandas[excel]") or #ic("pip install openpyxl xlrd").]

== JSON Files

Modern APIs typically return JSON:

#codeblock[
```python
# Read JSON file
df = pd.read_json("data.json")

# From a JSON string
data = '[{"a": 1, "b": 2}, {"a": 3, "b": 4}]'
df = pd.read_json(data)

# Nested JSON — must normalise
import json
with open("nested.json") as f:
    raw = json.load(f)
df = pd.json_normalize(raw, record_path="items", meta=["id", "name"])
```
]

=== Flattening Nested JSON

#codeblock[
```python
# Input:
# {"id": 1, "name": "Alice", "orders": [{"item": "book", "qty": 2}, {"item": "pen", "qty": 1}]}

df = pd.json_normalize(
    data,
    record_path="orders",
    meta=["id", "name"],
)
# Result:
#    item  qty  id   name
# 0  book    2   1  Alice
# 1   pen    1   1  Alice
```
]

== SQL Databases

Pandas can read directly from SQL databases via SQLAlchemy:

#codeblock[
```python
from sqlalchemy import create_engine

# SQLite
engine = create_engine("sqlite:///database.db")

# PostgreSQL
engine = create_engine("postgresql://user:pass@host:5432/db")

# MySQL
engine = create_engine("mysql+pymysql://user:pass@host:3306/db")

# Read entire table
df = pd.read_sql_table("tablename", engine)

# Read from a query
df = pd.read_sql_query("SELECT * FROM sales WHERE date >= '2026-01-01'", engine)

# Read via a query (convenience wrapper)
df = pd.read_sql("SELECT * FROM sales", engine)
```
]

#tip[For large databases, always filter in SQL rather than loading everything and then filtering in pandas. This reduces memory usage dramatically.]

== Parquet & Feather

Columnar storage formats — much faster and more compact than CSV:

#codeblock[
```python
# Parquet (requires pyarrow or fastparquet)
df = pd.read_parquet("data.parquet")
df.to_parquet("output.parquet", index=False)

# Feather / Arrow (very fast)
df = pd.read_feather("data.feather")
df.to_feather("output.feather")
```
]

#note[Parquet preserves data types better than CSV and compresses to 10-20% of the original size. Prefer Parquet for any serious data pipeline.]

== HTML Tables

Pandas can scrape tables from web pages:

#codeblock[
```python
tables = pd.read_html("https://en.wikipedia.org/wiki/List_of_countries_by_GDP")
df = tables[0]  # first table on the page

# Specific table by attribute
tables = pd.read_html("https://example.com/page.html", attrs={"class": "sortable"})
```
]

== Clipboard

Quick way to paste from a spreadsheet:

#codeblock[
```python
# Copy data from Excel/sheets, then:
df = pd.read_clipboard()
```
]

== Writing Data

#codeblock[
```python
# CSV
df.to_csv("output.csv", index=False)

# Excel (requires openpyxl)
with pd.ExcelWriter("output.xlsx") as writer:
    df.to_excel(writer, sheet_name="Sheet1", index=False)

# JSON
df.to_json("output.json", orient="records", indent=2)

# Parquet
df.to_parquet("output.parquet", index=False)

# SQL
df.to_sql("tablename", engine, if_exists="replace", index=False)
```
]

=== Write Parameters

#codeblock[
```python
df.to_csv(
    "output.csv",
    sep=",",          # delimiter
    na_rep="NULL",    # how to represent NaN
    float_format="%.2f",  # float formatting
    encoding="utf-8",
    index=False,      # don't write row index
    header=True,      # write column names
    compression="gzip",  # compress on-the-fly
)
```
]

== Summary

| Format | Read function | Write function |
|---|---|---|
| CSV | #ic("pd.read_csv()") | #ic("df.to_csv()") |
| Excel | #ic("pd.read_excel()") | #ic("df.to_excel()") |
| JSON | #ic("pd.read_json()") | #ic("df.to_json()") |
| Parquet | #ic("pd.read_parquet()") | #ic("df.to_parquet()") |
| Feather | #ic("pd.read_feather()") | #ic("df.to_feather()") |
| SQL | #ic("pd.read_sql()") | #ic("df.to_sql()") |
| HTML | #ic("pd.read_html()") | - |
| Clipboard | #ic("pd.read_clipboard()") | - |

== Exercises

1. Download a CSV from Kaggle or data.gov and read it with #ic("pd.read_csv()"). Use #ic("df.info()") to check the inferred types.
2. Read the same data from CSV and Parquet. Compare file sizes and read times with #ic("%timeit").
3. Create a simple SQLite database with #ic("sqlalchemy"), insert a pandas DataFrame, and read it back with #ic("pd.read_sql()").
4. Find a Wikipedia table, scrape it with #ic("pd.read_html()"), and clean it.
5. Export a DataFrame to Excel with multiple sheets using #ic("pd.ExcelWriter").
