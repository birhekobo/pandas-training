// ============================================================
// Chapter 14 — Real-World Projects
// ============================================================

#import "../common.typ": *

= Real-World Projects

This chapter presents five real-world projects that integrate everything you have learned. Each project includes a problem statement, dataset description, suggested approach, and deliverables.

== Project 1: Sales Analytics Dashboard

=== Problem

The sales director needs a weekly dashboard showing revenue trends, top-performing products, regional breakdowns, and year-over-year comparisons. The data lives in three CSV files: transactions, products, and stores.

=== Dataset

| File | Columns |
|---|---|
| #ic("transactions.csv") | #ic("transaction_id, date, store_id, product_id, quantity, price") |
| #ic("products.csv") | #ic("product_id, product_name, category, unit_cost") |
| #ic("stores.csv") | #ic("store_id, store_name, region, city") |

=== Approach

#codeblock[
```python
# 1. Load and merge
transactions = pd.read_csv("transactions.csv")
products = pd.read_csv("products.csv")
stores = pd.read_csv("stores.csv")

df = (
    transactions
    .merge(products, on="product_id", how="left")
    .merge(stores, on="store_id", how="left")
    .assign(
        revenue=lambda x: x["quantity"] * x["price"],
        profit=lambda x: (x["price"] - x["unit_cost"]) * x["quantity"],
        date=lambda x: pd.to_datetime(x["date"]),
    )
    .set_index("date")
    .sort_index()
)

# 2. Weekly aggregation
weekly = df.resample("W").agg(
    total_revenue=("revenue", "sum"),
    total_profit=("profit", "sum"),
    num_transactions=("transaction_id", "count"),
)

# 3. Top products
top_products = (
    df.groupby("product_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 4. Regional breakdown
regional = df.groupby("region").agg(
    revenue=("revenue", "sum"),
    profit=("profit", "sum"),
    margin=("profit", lambda x: x.sum() / df.loc[x.index, "revenue"].sum() * 100),
)

# 5. Year-over-year comparison
df["year"] = df.index.year
yoy = df.groupby([df.index.year, df.index.month])["revenue"].sum().unstack(0)
yoy["yoy_growth"] = (yoy[2026] - yoy[2025]) / yoy[2025] * 100
```
]

=== Deliverables

- Cleaned and merged dataset
- Weekly revenue and profit trend chart
- Top 10 products by revenue (horizontal bar chart)
- Regional performance heatmap
- Year-over-year growth summary table
- Single-page PDF dashboard (use matplotlib subplots)

== Project 2: Customer Segmentation

=== Problem

The marketing team wants to segment customers based on their purchasing behaviour: frequency, monetary value, and recency (RFM analysis). Segments will guide targeted marketing campaigns.

=== Dataset

#ic("orders.csv") with columns: #ic("customer_id, order_date, order_amount, product_category")

=== Approach

#codeblock[
```python
# 1. Compute recency, frequency, monetary value
reference_date = pd.Timestamp("2026-12-31")

rfm = (
    df
    .groupby("customer_id")
    .agg(
        recency=("order_date", lambda x: (reference_date - x.max()).days),
        frequency=("order_date", "nunique"),
        monetary=("order_amount", "sum"),
    )
)

# 2. Assign quartile scores
rfm["R_quartile"] = pd.qcut(rfm["recency"], 4, labels=[4, 3, 2, 1])
rfm["F_quartile"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4])
rfm["M_quartile"] = pd.qcut(rfm["monetary"], 4, labels=[1, 2, 3, 4])

# 3. Composite RFM score
rfm["RFM_score"] = (
    rfm["R_quartile"].astype(int)
    + rfm["F_quartile"].astype(int)
    + rfm["M_quartile"].astype(int)
)

# 4. Segment labels
def segment(score):
    if score >= 10:
        return "Champions"
    elif score >= 8:
        return "Loyal"
    elif score >= 6:
        return "Potential"
    elif score >= 4:
        return "At Risk"
    else:
        return "Lost"

rfm["segment"] = rfm["RFM_score"].apply(segment)

# 5. Segment summary
summary = rfm.groupby("segment").agg(
    count=("RFM_score", "size"),
    avg_monetary=("monetary", "mean"),
    avg_frequency=("frequency", "mean"),
)
print(summary)
```
]

=== Deliverables

- DataFrame with RFM scores and segment labels
- Segment size distribution (pie or bar chart)
- Monetary value box plot by segment
- Actionable recommendations for each segment

== Project 3: Financial Time-Series Analysis

=== Problem

Analyse a portfolio of stocks: calculate returns, volatility, correlations, and backtest a simple moving-average crossover strategy.

=== Dataset

Historical daily prices for 5 stocks (AAPL, GOOGL, MSFT, AMZN, TSLA) from Yahoo Finance, 2020–2026.

=== Approach

#codeblock[
```python
import yfinance as yf

# 1. Download data
tickers = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]
prices = yf.download(tickers, start="2020-01-01", end="2026-12-31")["Adj Close"]

# 2. Daily returns
returns = prices.pct_change().dropna()

# 3. Cumulative returns
cumulative = (1 + returns).cumprod()

# 4. Volatility (30-day rolling)
volatility = returns.rolling(30).std() * (252**0.5)  # annualised

# 5. Correlation
correlation = returns.corr()

# 6. Moving average crossover strategy
sma_20 = prices["AAPL"].rolling(20).mean()
sma_50 = prices["AAPL"].rolling(50).mean()
signals = pd.DataFrame(index=prices.index)
signals["signal"] = 0
signals.loc[sma_20 > sma_50, "signal"] = 1
signals["position"] = signals["signal"].diff()
signals["returns"] = returns["AAPL"] * signals["signal"].shift(1)
signals["cumulative"] = (1 + signals["returns"]).cumprod()
```
]

=== Deliverables

- Price and volume chart for each stock
- Cumulative returns comparison (line chart, all stocks)
- Correlation heatmap
- Rolling volatility chart
- Backtest results: total return, Sharpe ratio, max drawdown
- Strategy vs buy-and-hold comparison chart

== Project 4: Data Pipeline with Multiple Sources

=== Problem

Build an ETL pipeline that extracts data from a PostgreSQL database and an API, transforms and cleans it, and loads it into a Parquet data lake.

=== Approach

#codeblock[
```python
from sqlalchemy import create_engine
import requests
import json

# 1. Extract from SQL
engine = create_engine("postgresql://user:pass@host:5432/dw")
orders = pd.read_sql("SELECT * FROM orders WHERE order_date >= '2026-01-01'", engine)

# 2. Extract from REST API
response = requests.get("https://api.example.com/customers?updated_since=2026-01-01")
customers = pd.json_normalize(response.json())

# 3. Transform
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders["total"] = orders["quantity"] * orders["unit_price"]
orders = orders.dropna(subset=["customer_id"])

customers = customers.rename(columns={"id": "customer_id"})
customers["email"] = customers["email"].str.lower().str.strip()

# 4. Merge
df = orders.merge(customers[["customer_id", "name", "segment"]], on="customer_id", how="left")

# 5. Load to Parquet
df.to_parquet("data_lake/orders/2026/orders_2026.parquet", index=False, partition_cols=["month"])

# 6. Validation
assert df["customer_id"].nunique() == customers["customer_id"].nunique()
assert df["total"].isna().sum() == 0
```
]

=== Deliverables

- Working ETL script with error handling
- Schema validation checks
- Logging and monitoring
- Partitioned Parquet output

== Project 5: Text Data Analysis

=== Problem

Analyse customer reviews to extract sentiment, identify common themes, and track trends over time.

=== Dataset

A CSV of product reviews: #ic("review_id, product_id, review_date, review_text, rating")

=== Approach

#codeblock[
```python
# 1. Basic text features
df["word_count"] = df["review_text"].str.split().str.len()
df["char_count"] = df["review_text"].str.len()
df["avg_word_length"] = df["char_count"] / df["word_count"]

# 2. Sentiment analysis (using TextBlob or VADER)
from textblob import TextBlob
df["sentiment"] = df["review_text"].apply(
    lambda x: TextBlob(x).sentiment.polarity
)
df["sentiment_label"] = pd.cut(
    df["sentiment"],
    bins=[-1, -0.1, 0.1, 1],
    labels=["negative", "neutral", "positive"],
)

# 3. Monthly sentiment trend
monthly_sentiment = (
    df.set_index("review_date")
    .resample("ME")["sentiment"]
    .mean()
)

# 4. Common words (positive vs negative)
from collections import Counter

positive_reviews = df[df["sentiment_label"] == "positive"]["review_text"]
negative_reviews = df[df["sentiment_label"] == "negative"]["review_text"]

def top_words(texts, n=20):
    words = " ".join(texts).lower().split()
    words = [w for w in words if len(w) > 3]
    return Counter(words).most_common(n)

print("Top positive words:", top_words(positive_reviews))
print("Top negative words:", top_words(negative_reviews))
```
]

=== Deliverables

- Sentiment distribution chart
- Monthly sentiment trend line
- Word clouds for positive and negative reviews
- Rating vs sentiment correlation analysis

== Summary

These five projects cover the full spectrum of data analysis skills:

1. *Sales Dashboard* — merging, aggregation, visualisation
2. *Customer Segmentation* — grouping, scoring, business insights
3. *Financial Analysis* — time-series, rolling calculations, backtesting
4. *ETL Pipeline* — multiple data sources, transformation, persistence
5. *Text Analysis* — string processing, NLP, trend analysis

Pick one project and complete it end-to-end. The next chapter provides a capstone project that combines all these elements.
