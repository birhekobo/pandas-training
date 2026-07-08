"""
Module 5 Solution: Reading Data
--------------------------------
Load data from CSV, Excel, and JSON files; handle different file paths.
"""

from typing import Dict, Any
import pandas as pd
import numpy as np

import os

print("=" * 60)
print("TASK 1: Read CSV")
print("=" * 60)

sales_path: str = os.path.join('..', 'datasets', 'sales', 'sales_data.csv')
df_sales: pd.DataFrame = pd.read_csv(sales_path)
print(f"Sales CSV: {df_sales.shape}")
print(f"Columns: {list(df_sales.columns)}")
print(f"First 3 rows:\n{df_sales.head(3)}\n")

print("\n" + "=" * 60)
print("TASK 2: Read with Parameters")
print("=" * 60)

df_parse: pd.DataFrame = pd.read_csv(sales_path, parse_dates=['date'], index_col=0)
print(f"With parse_dates: {df_parse.shape}")
print(f"Index type: {df_parse.index.dtype}\n")

df_cols: pd.DataFrame = pd.read_csv(sales_path, usecols=['region', 'total_revenue', 'profit'])
print(f"With usecols: {df_cols.shape}")
print(f"First 3 rows:\n{df_cols.head(3)}\n")

print("\n" + "=" * 60)
print("TASK 3: Read JSON")
print("=" * 60)

json_path: str = os.path.join('..', 'datasets', 'sample_vegetation_data.json')
df_json: pd.DataFrame = pd.read_json(json_path)
print(f"JSON data: {df_json.shape}")
print(f"First 3 rows:\n{df_json.head(3)}\n")

print("\n" + "=" * 60)
print("TASK 4: Read Excel (if openpyxl available)")
print("=" * 60)

try:
    df_excel: pd.DataFrame = pd.read_excel(sales_path.replace('.csv', '.xlsx'))
    print(f"Excel data: {df_excel.shape}")
except Exception:
    print("Excel file not found or openpyxl not installed — skipping.")

print("\n" + "=" * 60)
print("TASK 5: Handle Encoding Issues")
print("=" * 60)

encodings: List[str] = ['utf-8', 'latin1', 'ISO-8859-1', 'cp1252']
for enc in encodings:
    try:
        df_test: pd.DataFrame = pd.read_csv(sales_path, encoding=enc, nrows=5)
        print(f"Encoding '{enc}': OK")
        break
    except UnicodeDecodeError:
        print(f"Encoding '{enc}': Failed")

print("\n" + "=" * 60)
print("TASK 6: Large File Chunking")
print("=" * 60)

chunk_iter: pd.io.parsers.TextFileReader = pd.read_csv(sales_path, chunksize=100)
chunks: List[pd.DataFrame] = []
for i, chunk in enumerate(chunk_iter):
    chunks.append(chunk)
    if i == 0:
        print(f"Chunk 0 shape: {chunk.shape}")
df_full: pd.DataFrame = pd.concat(chunks, ignore_index=True)
print(f"Full dataset from chunks: {df_full.shape}")

print("\nAll reading data tasks completed successfully.")
