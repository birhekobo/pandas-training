"""Module 05: Reading Data into Pandas.

Demonstrates reading data from various file formats: CSV, Excel, JSON,
SQLite, HTML, and Parquet. Each function creates a sample file, reads
it back, and displays the contents with error handling.
"""

import sys
import os
import json
import tempfile
from typing import Any, NoReturn

import pandas as pd
import numpy as np


def read_csv_demo() -> None:
    """Create a sample CSV file, read it with pandas, and display."""
    print("=" * 60)
    print("CSV Reading Demo")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.csv")

    try:
        pd.DataFrame({
            "Name": ["Alice", "Bob", "Charlie"],
            "Age": [25, 30, 35],
            "Salary": [50000, 60000, 70000],
        }).to_csv(filepath, index=False)
        print(f"  Written CSV: {filepath}")

        df: pd.DataFrame = pd.read_csv(filepath)
        print("  Read CSV result:")
        print(df)
        print()
    except (OSError, pd.errors.ParserError) as e:
        print(f"  CSV Error: {e}\n")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}\n")


def read_excel_demo() -> None:
    """Create a sample Excel file, read it with pandas, and display.

    Falls back to CSV if openpyxl is not available.
    """
    print("=" * 60)
    print("Excel Reading Demo")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.xlsx")

    try:
        pd.DataFrame({
            "Product": ["Widget A", "Widget B", "Widget C"],
            "Price": [9.99, 14.99, 19.99],
            "Stock": [150, 75, 200],
        }).to_excel(filepath, index=False, sheet_name="Products")
        print(f"  Written Excel: {filepath}")

        df: pd.DataFrame = pd.read_excel(filepath, sheet_name="Products")
        print("  Read Excel result:")
        print(df)
        print()
    except ImportError:
        print("  openpyxl not installed. Skipping Excel demo.\n")
    except (OSError, ValueError) as e:
        print(f"  Excel Error: {e}\n")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}\n")


def read_json_demo() -> None:
    """Create a sample JSON file, read it with pandas, and display."""
    print("=" * 60)
    print("JSON Reading Demo")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.json")

    try:
        records: list[dict[str, Any]] = [
            {"City": "New York", "Population": 8336817, "Area_km2": 783.8},
            {"City": "Los Angeles", "Population": 3979576, "Area_km2": 1213.9},
            {"City": "Chicago", "Population": 2693976, "Area_km2": 589.7},
        ]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(records, f)
        print(f"  Written JSON: {filepath}")

        df: pd.DataFrame = pd.read_json(filepath)
        print("  Read JSON result:")
        print(df)
        print()
    except (OSError, ValueError) as e:
        print(f"  JSON Error: {e}\n")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}\n")


def read_sql_demo() -> None:
    """Create a temporary SQLite DB, query it with pandas, and display."""
    print("=" * 60)
    print("SQL Reading Demo")
    print("=" * 60)

    try:
        import sqlite3
    except ImportError:
        print("  sqlite3 not available. Skipping SQL demo.\n")
        return

    tmpdir: str = tempfile.gettempdir()
    db_path: str = os.path.join(tmpdir, "pandas_demo_sample.db")

    try:
        conn: sqlite3.Connection = sqlite3.connect(db_path)
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS employees ("
            "id INTEGER PRIMARY KEY, name TEXT, dept TEXT, salary REAL)"
        )
        cursor.executemany(
            "INSERT INTO employees (name, dept, salary) VALUES (?, ?, ?)",
            [
                ("Alice", "Engineering", 85000),
                ("Bob", "Marketing", 62000),
                ("Charlie", "Engineering", 95000),
            ],
        )
        conn.commit()
        print(f"  Created SQLite DB: {db_path}")

        df: pd.DataFrame = pd.read_sql_query(
            "SELECT * FROM employees WHERE salary > 60000", conn
        )
        print("  Read SQL result:")
        print(df)
        print()

        conn.close()
    except (OSError, ValueError) as e:
        print(f"  SQL Error: {e}\n")
    finally:
        if os.path.exists(db_path):
            os.remove(db_path)
            print(f"  Cleaned up: {db_path}\n")


def read_html_demo() -> None:
    """Create a sample HTML file with a table, read it, and display."""
    print("=" * 60)
    print("HTML Reading Demo")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.html")

    html_content: str = """
    <html><body>
    <table>
        <thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
        <tbody>
            <tr><td>Apple</td><td>10</td><td>1.50</td></tr>
            <tr><td>Banana</td><td>20</td><td>0.75</td></tr>
            <tr><td>Cherry</td><td>15</td><td>2.00</td></tr>
        </tbody>
    </table>
    </body></html>
    """

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"  Written HTML: {filepath}")

        tables: list[pd.DataFrame] = pd.read_html(filepath)
        if tables:
            print("  Read HTML result (first table):")
            print(tables[0])
        else:
            print("  No tables found in HTML.")
        print()
    except (OSError, ValueError) as e:
        print(f"  HTML Error: {e}\n")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}\n")


def read_parquet_demo() -> None:
    """Create a sample Parquet file, read it with pandas, and display.

    Falls back with a message if pyarrow or fastparquet is not installed.
    """
    print("=" * 60)
    print("Parquet Reading Demo")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.parquet")

    try:
        rng = np.random.default_rng(seed=99)
        pd.DataFrame({
            "id": range(100),
            "value": rng.normal(loc=50, scale=15, size=100),
            "category": rng.choice(["A", "B", "C"], size=100),
        }).to_parquet(filepath, index=False)
        print(f"  Written Parquet: {filepath}")

        df: pd.DataFrame = pd.read_parquet(filepath)
        print("  Read Parquet result (first 5 rows):")
        print(df.head())
        print(f"  Shape: {df.shape}")
        print()
    except ImportError:
        print("  pyarrow / fastparquet not installed. Skipping Parquet demo.\n")
    except (OSError, ValueError) as e:
        print(f"  Parquet Error: {e}\n")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}\n")


def main() -> NoReturn:
    """Run all data reading demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 05: READING DATA INTO PANDAS")
    print("=" * 60 + "\n")

    read_csv_demo()
    read_excel_demo()
    read_json_demo()
    read_sql_demo()
    read_html_demo()
    read_parquet_demo()

    print("Module 05 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
