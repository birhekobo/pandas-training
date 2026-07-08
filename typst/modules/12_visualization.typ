// ============================================================
// Chapter 12 — Visualization
// ============================================================

#import "../common.typ": *

= Visualization

Visualization is an essential part of data analysis — for exploring your data, communicating results, and identifying patterns that numbers alone cannot reveal. Pandas integrates tightly with matplotlib and provides convenient plotting methods directly on DataFrames.

== Setup

#codeblock[
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# For inline display in Jupyter
%matplotlib inline

# Better default styles
plt.style.use("seaborn-v0_8-darkgrid")
# Or: plt.style.use("ggplot")
# Or: plt.style.use("fivethirtyeight")
```
]

== Pandas Built-in Plotting

=== Line Plot

#codeblock[
```python
df = pd.read_csv("daily_sales.csv", parse_dates=["date"], index_col="date")

df["revenue"].plot(figsize=(12, 6), title="Daily Revenue")
plt.ylabel("Revenue ($)")
plt.show()

# Multiple columns
df[["revenue", "revenue_sma7"]].plot(figsize=(12, 6))
plt.title("Revenue with 7-day SMA")
plt.show()
```
]

=== Bar Plot

#codeblock[
```python
# Aggregated data
monthly = df.resample("ME")["revenue"].sum()

# Vertical bar
monthly.plot(kind="bar", figsize=(12, 6))
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.show()

# Horizontal bar
monthly.plot(kind="barh", figsize=(8, 10))

# Grouped bar
df.groupby(["category", "region"])["revenue"].sum().unstack().plot(
    kind="bar", figsize=(12, 6)
)
```
]

=== Histogram

#codeblock[
```python
df["price"].plot(
    kind="hist",
    bins=50,
    figsize=(10, 6),
    edgecolor="white",
)
plt.title("Price Distribution")
plt.xlabel("Price ($)")
plt.show()

# Stacked histogram by category
df[df["category"].isin(["Electronics", "Books"])].groupby("category")["price"].plot(
    kind="hist", bins=30, alpha=0.5, legend=True
)
plt.show()
```
]

=== Box Plot

#codeblock[
```python
df.boxplot(column="price", by="category", figsize=(12, 6))
plt.title("Price Distribution by Category")
plt.suptitle("")
plt.show()

# Horizontal box plot
df.boxplot(column="price", by="category", vert=False)
```
]

=== Scatter Plot

#codeblock[
```python
df.plot.scatter(
    x="price",
    y="quantity",
    s=df["revenue"] / 10,      # point size by revenue
    alpha=0.5,
    figsize=(10, 8),
)
plt.title("Price vs Quantity")
plt.show()
```
]

=== Area Plot

#codeblock[
```python
df.resample("ME")["revenue"].sum().plot(
    kind="area",
    figsize=(12, 6),
    alpha=0.5,
)
plt.title("Cumulative Monthly Revenue")
plt.show()
```
]

=== Pie Chart

#codeblock[
```python
df.groupby("category")["revenue"].sum().plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(8, 8),
)
plt.title("Revenue by Category")
plt.ylabel("")
plt.show()
```
]

=== Hexbin Plot (for dense scatter data)

#codeblock[
```python
df.plot.hexbin(
    x="price",
    y="revenue",
    gridsize=20,
    figsize=(10, 8),
    cmap="Blues",
)
plt.show()
```
]

== Customising Plots

#codeblock[
```python
fig, ax = plt.subplots(figsize=(12, 6))

# Plot data
df["revenue"].plot(ax=ax, label="Daily Revenue", color="#1a5276", linewidth=1)
df["revenue_sma7"].plot(ax=ax, label="7-Day SMA", color="#e67e22", linewidth=2, linestyle="--")

# Customise
ax.set_title("Revenue Analysis — 2026", fontsize=16, fontweight="bold", color="#1a5276")
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Revenue ($)", fontsize=12)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3)

# Add annotation
ax.annotate(
    "Peak revenue",
    xy=(df["revenue"].idxmax(), df["revenue"].max()),
    xytext=(20, 20),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="red"),
)

plt.tight_layout()
plt.show()
```
]

== Subplots

#codeblock[
```python
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Top-left: Line plot
df["revenue"].plot(ax=axes[0, 0], title="Revenue", color="#1a5276")
axes[0, 0].set_ylabel("$")

# Top-right: Histogram
df["price"].plot(ax=axes[0, 1], kind="hist", bins=40, color="#27ae60")
axes[0, 1].set_title("Price Distribution")

# Bottom-left: Box plot
df.boxplot(column="revenue", by="category", ax=axes[1, 0])
axes[1, 0].set_title("Revenue by Category")

# Bottom-right: Scatter
df.plot.scatter(ax=axes[1, 1], x="price", y="revenue", alpha=0.3, color="#e67e22")
axes[1, 1].set_title("Price vs Revenue")

plt.tight_layout()
plt.show()
```
]

== Seaborn Integration

Seaborn provides statistically-aware visualizations and works directly with DataFrames:

#codeblock[
```python
import seaborn as sns

# Distribution plot
sns.histplot(data=df, x="price", hue="category", bins=40)
plt.show()

# Box plot with Seaborn
sns.boxplot(data=df, x="category", y="price")
plt.show()

# Violin plot
sns.violinplot(data=df, x="category", y="price")
plt.show()

# Pair plot (scatter matrix)
sns.pairplot(df[["price", "quantity", "revenue"]])
plt.show()

# Heatmap (correlation)
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.show()
```
]

== Saving Figures

#codeblock[
```python
# Save as PNG (high resolution)
plt.savefig("revenue_plot.png", dpi=300, bbox_inches="tight")

# Save as PDF (vector graphics)
plt.savefig("revenue_plot.pdf", bbox_inches="tight")

# Save as SVG (for web)
plt.savefig("revenue_plot.svg", bbox_inches="tight")
```
]

#note[Save as PDF or SVG when you need vector graphics for publications. Use PNG with #ic("dpi=300") for presentations and web use.]

== Advanced: Time-Series Visualization

#codeblock[
```python
fig, ax = plt.subplots(3, 1, figsize=(14, 10), sharex=True)

# Original series
df["revenue"].plot(ax=ax[0], title="Daily Revenue", color="#1a5276")
ax[0].set_ylabel("$")

# Rolling statistics
df["revenue"].rolling(30).mean().plot(ax=ax[1], title="30-Day Rolling Mean", color="#27ae60")
df["revenue"].rolling(30).std().plot(ax=ax[1], title="30-Day Rolling Std", color="#e67e22", alpha=0.7)

# Monthly aggregation
monthly = df.resample("ME")["revenue"].sum()
monthly.plot(ax=ax[2], kind="bar", title="Monthly Revenue", color="#8e44ad")
ax[2].set_ylabel("$")

plt.tight_layout()
plt.show()
```
]

== Interactive Visualization

=== Plotly

#codeblock[
```python
# pip install plotly
import plotly.express as px

fig = px.line(df, x=df.index, y="revenue", title="Interactive Revenue")
fig.show()

fig = px.bar(monthly, x=monthly.index, y="revenue", title="Monthly Revenue")
fig.show()
```
]

=== Auto-visualization with Pandas-Profiling

#codeblock[
```python
from ydata_profiling import ProfileReport
profile = ProfileReport(df, title="Data Profile", explorative=True)
profile.to_file("report.html")
```
]

== Summary

| Plot Type | Pandas Method | Best For |
|---|---|---|
| Line | #ic("df.plot()") | Time series, trends |
| Bar | #ic("df.plot(kind='bar')") | Categorical comparisons |
| Histogram | #ic("df.plot(kind='hist')") | Distributions |
| Box | #ic("df.boxplot()") | Spread and outliers |
| Scatter | #ic("df.plot.scatter()") | Correlation |
| Area | #ic("df.plot(kind='area')") | Cumulative totals |
| Hexbin | #ic("df.plot.hexbin()") | Dense scatter data |

== Exercises

1. Load a time-series dataset and create a line plot with a 7-day and 30-day rolling mean superimposed.
2. Create a 2×2 subplot grid showing four different chart types of the same dataset.
3. Use seaborn to create a pair plot of numeric columns in a dataset.
4. Customise a plot with title, labels, legend, grid, annotations, and a colour scheme of your choice.
5. Create an interactive Plotly chart for the same data and save it as HTML.
6. Design a dashboard-quality figure that tells a story from your data (e.g., revenue trends with key events annotated).
