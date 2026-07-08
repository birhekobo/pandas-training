# Module 9: Aggregation and Grouping

## Learning Objectives

By the end of this module, you will be able to:

- Group data using `.groupby()` for split-apply-combine operations
- Compute aggregate statistics (count, mean, median, std, min, max)
- Create pivot tables and cross-tabulations
- Use multiple aggregation functions simultaneously
- Work with hierarchical indices from group operations

---

```{note}
The split-apply-combine strategy is one of the most powerful patterns in Pandas. It allows you to break data into groups, apply a function, and combine results — all in a single fluent pipeline.
```

## GroupBy Basics

The `.groupby()` method splits a DataFrame into groups based on one or more keys.

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Region": ["North", "South", "North", "South", "East", "East", "North", "South"],
    "Product": ["A", "A", "B", "B", "A", "B", "A", "A"],
    "Sales": [100, 150, 200, 120, 180, 90, 210, 130],
    "Quantity": [10, 15, 20, 12, 18, 9, 21, 13],
})

print(df)
```

### Grouping by a single column

```python
# Group by Region and compute mean
region_group = df.groupby("Region")
print(region_group["Sales"].mean())

# Equivalent one-liner
print(df.groupby("Region")["Sales"].mean())
```

### Grouping by multiple columns

```python
# Multi-column group
print(df.groupby(["Region", "Product"])["Sales"].sum())

# Unstack to get a pivot-like view
print(df.groupby(["Region", "Product"])["Sales"].sum().unstack(fill_value=0))
```

```{tip}
Use `.unstack()` on a grouped result to convert a MultiIndex Series into a DataFrame for easier reading and further manipulation.
```

## Aggregate Functions

### Single aggregate

```python
print(df.groupby("Region")["Sales"].agg("sum"))
print(df.groupby("Region")["Sales"].agg("count"))
print(df.groupby("Region")["Sales"].agg("std"))
```

### Multiple aggregates

```python
# Multiple aggregation functions on one column
print(df.groupby("Region")["Sales"].agg(["sum", "mean", "std", "min", "max", "count"]))
```

### Different aggregates per column

```python
# Dict mapping column names to aggregation functions
agg_dict = {
    "Sales": ["sum", "mean"],
    "Quantity": ["sum", "mean", "count"],
}
print(df.groupby("Region").agg(agg_dict))
```

### Named aggregation (Pandas 0.25+)

```python
# Clean, explicit column naming
result = df.groupby("Region").agg(
    total_sales=("Sales", "sum"),
    avg_sales=("Sales", "mean"),
    avg_qty=("Quantity", "mean"),
    transaction_count=("Sales", "count"),
)
print(result)
```

```{note}
Named aggregation with `agg(name=(col, func))` is the most readable approach for complex reports because it gives you full control over output column names.
```

## Transform and Filter

### Transform — broadcast group statistics

```python
# Add a column showing regional average sales
df["Region_Avg_Sales"] = df.groupby("Region")["Sales"].transform("mean")

# Compare each sale to its region average
df["Pct_of_Region_Avg"] = df["Sales"] / df["Region_Avg_Sales"] * 100

print(df)
```

### Filter — keep groups based on condition

```python
# Keep only regions where total sales > 300
result = df.groupby("Region").filter(lambda x: x["Sales"].sum() > 300)
print(result)
```

## Pivot Tables

Pivot tables provide a spreadsheet-style summary of data.

```python
# Simple pivot
pivot = pd.pivot_table(
    df,
    values="Sales",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0,
)
print(pivot)
```

### Multi-level pivot

```python
pivot = pd.pivot_table(
    df,
    values="Sales",
    index=["Region"],
    columns=["Product"],
    aggfunc=["sum", "mean"],
    fill_value=0,
    margins=True,       # Add row/column totals
    margins_name="Total",
)
print(pivot)
```

### Pivot with multiple values

```python
pivot = pd.pivot_table(
    df,
    values=["Sales", "Quantity"],
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0,
)
print(pivot)
```

```{tip}
Set `margins=True` to add "Total" rows and columns. This is invaluable for quickly checking that your pivot values sum correctly.
```

## Crosstab

`pd.crosstab()` computes a frequency table of two or more factors.

```python
# Basic cross-tabulation
print(pd.crosstab(df["Region"], df["Product"]))

# With margins (totals)
print(pd.crosstab(df["Region"], df["Product"], margins=True, margins_name="Total"))

# With values and aggregation
print(pd.crosstab(
    df["Region"],
    df["Product"],
    values=df["Sales"],
    aggfunc="sum",
    margins=True,
))
```

### Normalised crosstab

```python
# Row percentages
print(pd.crosstab(df["Region"], df["Product"], normalize="index"))

# Column percentages
print(pd.crosstab(df["Region"], df["Product"], normalize="columns"))

# Overall percentages
print(pd.crosstab(df["Region"], df["Product"], normalize="all"))
```

## Advanced GroupBy

### Custom aggregation functions

```python
def range_func(series):
    return series.max() - series.min()

result = df.groupby("Region")["Sales"].agg(["sum", "mean", range_func])
result.columns = ["Total", "Average", "Range"]
print(result)
```

### Grouping with categoricals

```python
df["Month"] = pd.Categorical(
    df["Region"],
    categories=["North", "South", "East", "West"],
    ordered=True,
)
```

### GroupBy with `.apply()`

```python
# Apply a custom function to each group
def top_n(grp, n=2):
    return grp.nlargest(n, "Sales")

print(df.groupby("Region").apply(top_n, n=2))
```

## Practical Example: Sales Dashboard

```python
# Generate realistic sales data
np.random.seed(42)
dates = pd.date_range("2024-01-01", periods=100, freq="D")
sales_df = pd.DataFrame({
    "Date": np.random.choice(dates, 500),
    "Region": np.random.choice(["North", "South", "East", "West"], 500),
    "Category": np.random.choice(["Electronics", "Clothing", "Food", "Books"], 500),
    "Sales": np.random.uniform(10, 500, 500),
    "Quantity": np.random.randint(1, 20, 500),
})

# Monthly regional sales
monthly = sales_df.groupby(
    [sales_df["Date"].dt.to_period("M"), "Region"]
)["Sales"].sum().unstack()
print(monthly.head())

# Category performance
category_stats = sales_df.groupby("Category").agg(
    total_sales=("Sales", "sum"),
    avg_sale=("Sales", "mean"),
    total_qty=("Quantity", "sum"),
    transactions=("Sales", "count"),
).sort_values("total_sales", ascending=False)
print(category_stats)

# Cross-tab of Region vs Category
print(pd.crosstab(
    sales_df["Region"],
    sales_df["Category"],
    values=sales_df["Sales"],
    aggfunc="sum",
    margins=True,
    normalize="columns",
))
```

## Performance Tips

```python
# Use observed=True for categorical groupby (much faster)
df_cat = df.copy()
df_cat["Region"] = df_cat["Region"].astype("category")
result = df_cat.groupby("Region", observed=True)["Sales"].sum()
```

```{warning}
When grouping by columns with many unique values, the `observed=True` parameter (for categorical dtypes) can yield dramatic speed improvements by only iterating over observed combinations rather than all possible ones.
```

## Summary

- `.groupby()` splits data into groups for the split-apply-combine pattern
- Single or multiple aggregation functions with `.agg()`
- `.transform()` broadcasts group results back to the original shape
- `.filter()` keeps entire groups based on a condition
- `pd.pivot_table()` creates spreadsheet-style summaries with multiple index/column levels
- `pd.crosstab()` computes frequency tables, optionally with values and normalisation
- Named aggregation provides clean output column naming

## Exercises

Using this dataset:

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Store": ["A", "A", "B", "B", "C", "C", "A", "B", "C"],
    "Product": ["Widget", "Gadget", "Widget", "Gadget", "Widget", "Gadget", "Gadget", "Widget", "Widget"],
    "Sales": [120, 200, 150, 80, 300, 250, 180, 90, 110],
    "Cost": [60, 100, 75, 40, 150, 125, 90, 45, 55],
})
```

1. Group by Store and compute total Sales, average Sales, and count of transactions
2. Create a pivot table showing Sales by Store (rows) and Product (columns)
3. Create a crosstab of Store vs Product with margins, showing the sum of Sales
4. Use `.transform()` to add a column showing each product's percentage of its store's total sales
5. Filter to keep only stores with total Sales > 300
6. Add a profit column (`Sales - Cost`) and compute store-level profit statistics

## Further Reading

- [Pandas GroupBy Documentation](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Pandas Pivot Tables](https://pandas.pydata.org/docs/user_guide/reshaping.html)
- [Pandas Crosstab Reference](https://pandas.pydata.org/docs/reference/api/pandas.crosstab.html)
