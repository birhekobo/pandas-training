// ============================================================
// Chapter 16 — Capstone Project
// ============================================================

#import "../common.typ": *

= Capstone Project: Global E-Commerce Analytics Platform

The capstone project ties together every concept covered in this course. You will build a complete analytics platform for a global e-commerce company, processing millions of transactions, generating insights, and producing a professional report.

== Overview

You are a data analyst at *ShopGlobal*, an international e-commerce platform operating in 15 countries. The VP of Analytics has asked you to build a comprehensive analytics pipeline that answers key business questions and produces a quarterly report for the executive team.

== Dataset

The dataset contains 4 CSV files (synthetic, generate them with the provided script):

- #ic("orders.csv") — 500,000 orders
- #ic("customers.csv") — 50,000 customers
- #ic("products.csv") — 10,000 products
- #ic("reviews.csv") — 200,000 reviews

=== Orders

| Column | Description |
|---|---|
| #ic("order_id") | Unique order identifier |
| #ic("customer_id") | Customer foreign key |
| #ic("product_id") | Product foreign key |
| #ic("order_date") | Date of purchase |
| #ic("quantity") | Units purchased |
| #ic("unit_price") | Price per unit |
| #ic("shipping_cost") | Shipping cost |
| #ic("payment_method") | Credit Card / PayPal / Bank Transfer |
| #ic("country") | Shipping country |

=== Customers

| Column | Description |
|---|---|
| #ic("customer_id") | Unique customer identifier |
| #ic("name") | Full name |
| #ic("email") | Email address |
| #ic("signup_date") | Account creation date |
| #ic("country") | Customer country |
| #ic("loyalty_tier") | Bronze / Silver / Gold / Platinum |

=== Products

| Column | Description |
|---|---|
| #ic("product_id") | Unique product identifier |
| #ic("product_name") | Product name |
| #ic("category") | Product category |
| #ic("subcategory") | Product subcategory |
| #ic("unit_cost") | Cost to the company |
| #ic("supplier") | Supplier name |

=== Reviews

| Column | Description |
|---|---|
| #ic("review_id") | Unique review identifier |
| #ic("product_id") | Product foreign key |
| #ic("customer_id") | Customer foreign key |
| #ic("review_date") | Date of review |
| #ic("rating") | 1–5 star rating |
| #ic("review_text") | Free-text review |

== Generate the Data

#codeblock[
```python
import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()
np.random.seed(42)

countries = ["US", "UK", "DE", "FR", "JP", "AU", "CA", "BR", "IN", "CN",
             "KR", "MX", "IT", "ES", "NL"]
loyalty_tiers = ["Bronze", "Silver", "Gold", "Platinum"]
categories = ["Electronics", "Clothing", "Books", "Home & Garden",
              "Sports", "Beauty", "Toys", "Food"]
payments = ["Credit Card", "PayPal", "Bank Transfer"]

# Customers
customers = pd.DataFrame({
    "customer_id": range(1, 50001),
    "name": [fake.name() for _ in range(50000)],
    "email": [fake.email() for _ in range(50000)],
    "signup_date": [fake.date_between(start_date="-5y", end_date="today")
                    for _ in range(50000)],
    "country": [np.random.choice(countries) for _ in range(50000)],
    "loyalty_tier": [np.random.choice(loyalty_tiers, p=[0.4, 0.3, 0.2, 0.1])
                     for _ in range(50000)],
})

# Products
products = pd.DataFrame({
    "product_id": range(1, 10001),
    "product_name": [fake.word().title() + " " + fake.word().title()
                     for _ in range(10000)],
    "category": [np.random.choice(categories) for _ in range(10000)],
    "subcategory": [fake.word() for _ in range(10000)],
    "unit_cost": np.round(np.random.uniform(5, 200, 10000), 2),
    "supplier": [fake.company() for _ in range(10000)],
})

# Orders
orders = pd.DataFrame({
    "order_id": range(1, 500001),
    "customer_id": np.random.randint(1, 50001, 500000),
    "product_id": np.random.randint(1, 10001, 500000),
    "order_date": [fake.date_between(start_date="2024-01-01", end_date="2026-12-31")
                   for _ in range(500000)],
    "quantity": np.random.randint(1, 10, 500000),
    "unit_price": np.round(np.random.uniform(10, 500, 500000), 2),
    "shipping_cost": np.round(np.random.uniform(0, 25, 500000), 2),
    "payment_method": [np.random.choice(payments) for _ in range(500000)],
    "country": [np.random.choice(countries) for _ in range(500000)],
})

# Reviews
reviews = pd.DataFrame({
    "review_id": range(1, 200001),
    "product_id": np.random.randint(1, 10001, 200000),
    "customer_id": np.random.randint(1, 50001, 200000),
    "review_date": [fake.date_between(start_date="2024-01-01", end_date="2026-12-31")
                    for _ in range(200000)],
    "rating": np.random.choice([1, 2, 3, 4, 5], 200000, p=[0.05, 0.1, 0.2, 0.3, 0.35]),
    "review_text": [fake.sentence(nb_words=20) for _ in range(200000)],
})

# Save
customers.to_csv("capstone_customers.csv", index=False)
products.to_csv("capstone_products.csv", index=False)
orders.to_csv("capstone_orders.csv", index=False)
reviews.to_csv("capstone_reviews.csv", index=False)
```
]

#note[Generate the data once. It will be ~250 MB on disk — representative of a real-world dataset.]

== Phase 1: Data Ingestion and Cleaning

#codeblock[
```python
# Load data
orders = pd.read_csv("capstone_orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("capstone_customers.csv", parse_dates=["signup_date"])
products = pd.read_csv("capstone_products.csv")
reviews = pd.read_csv("capstone_reviews.csv", parse_dates=["review_date"])

# Merge into a single DataFrame
df = (
    orders
    .merge(customers, on="customer_id", how="left")
    .merge(products, on="product_id", how="left")
    .merge(reviews, on=["customer_id", "product_id"], how="left")
)

# Derived columns
df["revenue"] = df["quantity"] * df["unit_price"]
df["profit"] = (df["unit_price"] - df["unit_cost"]) * df["quantity"]
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.month
df["order_quarter"] = df["order_date"].dt.quarter

# Data quality check
print(f"Rows: {len(df):,}")
print(f"Missing revenue: {df['revenue'].isna().sum():,}")
print(f"Negative prices: {(df['unit_price'] < 0).sum()}")
print(f"Duplicate orders: {df['order_id'].duplicated().sum()}")
```
]

=== Deliverables
- Clean, merged DataFrame with derived columns
- Data quality report (missing values, outliers, duplicates)

== Phase 2: Business Metrics and KPIs

Compute the following KPIs:

#codeblock[
```python
# Overall metrics
total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_id"].nunique()
avg_order_value = df.groupby("order_id")["revenue"].sum().mean()

# Conversion metrics
customers_with_orders = df["customer_id"].nunique()
customers_with_reviews = reviews["customer_id"].nunique()
review_rate = customers_with_reviews / customers_with_orders * 100

# Customer metrics
ltv = df.groupby("customer_id")["revenue"].sum()
avg_ltv = ltv.mean()
ltv_by_tier = df.groupby("loyalty_tier")["revenue"].sum() / df.groupby("loyalty_tier")["customer_id"].nunique()

# Product metrics
top_products = df.groupby("product_name").agg(
    revenue=("revenue", "sum"),
    orders=("order_id", "count"),
    avg_rating=("rating", "mean"),
).sort_values("revenue", ascending=False).head(20)

# Country metrics
country_metrics = df.groupby("country").agg(
    revenue=("revenue", "sum"),
    orders=("order_id", "nunique"),
    customers=("customer_id", "nunique"),
).sort_values("revenue", ascending=False)

print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Average Order Value: ${avg_order_value:,.2f}")
print(f"Average LTV: ${avg_ltv:,.2f}")
```
]

=== Deliverables
- KPI dashboard with 8–10 key metrics
- Metrics broken down by country, category, loyalty tier, and time period

== Phase 3: Time-Series Analysis

#codeblock[
```python
# Set index for time-series
ts = df.set_index("order_date").sort_index()

# Monthly revenue trend
monthly_revenue = ts.resample("ME")["revenue"].sum()

# Year-over-year growth
monthly_revenue.index = monthly_revenue.index.to_period("M")
yoy_growth = monthly_revenue.pct_change(periods=12) * 100

# 7-day rolling revenue
daily_revenue = ts.resample("D")["revenue"].sum()
daily_revenue_sma7 = daily_revenue.rolling(7).mean()

# Seasonality — average revenue by month
monthly_pattern = df.groupby("order_month")["revenue"].mean()

# Day-of-week analysis
df["dow"] = pd.to_datetime(df["order_date"]).dt.dayofweek
dow_revenue = df.groupby("dow")["revenue"].mean()
```
]

=== Deliverables
- Monthly revenue trend (line chart)
- Year-over-year growth rate chart
- 7-day rolling average chart
- Seasonality pattern (monthly and day-of-week)
- Forecast next quarter's revenue using a simple moving average

== Phase 4: Customer Segmentation

#codeblock[
```python
# RFM analysis
reference_date = pd.Timestamp("2026-12-31")
rfm = df.groupby("customer_id").agg(
    recency=("order_date", lambda x: (reference_date - x.max()).days),
    frequency=("order_date", "nunique"),
    monetary=("revenue", "sum"),
)

# Segment scoring
rfm["R_score"] = pd.qcut(rfm["recency"], 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M_score"] = pd.qcut(rfm["monetary"], 4, labels=[1, 2, 3, 4]).astype(int)
rfm["total_score"] = rfm["R_score"] + rfm["F_score"] + rfm["M_score"]

# Cohorts — signup month vs behaviour
df["signup_month"] = df["signup_date"].dt.to_period("M")
df["order_month"] = df["order_date"].dt.to_period("M")
df["cohort_index"] = (df["order_month"] - df["signup_month"]).apply(lambda x: x.n)

cohort_pivot = df.groupby(["signup_month", "cohort_index"])["customer_id"].nunique().unstack()
cohort_pct = cohort_pivot.divide(cohort_pivot.iloc[:, 0], axis=0) * 100
```
]

=== Deliverables
- Customer segments with descriptions and size
- RFM score distribution
- Cohort retention heatmap
- Recommendations for each segment

== Phase 5: Product and Review Analysis

#codeblock[
```python
# Category performance
category_perf = df.groupby("category").agg(
    revenue=("revenue", "sum"),
    orders=("order_id", "nunique"),
    avg_rating=("rating", "mean"),
    return_rate=("rating", lambda x: (x <= 2).mean() * 100),
).sort_values("revenue", ascending=False)

# Sentiment from reviews
from textblob import TextBlob
review_sentiment = reviews.dropna(subset=["review_text"]).copy()
review_sentiment["sentiment"] = review_sentiment["review_text"].apply(
    lambda x: TextBlob(x).sentiment.polarity
)
review_sentiment["sentiment_label"] = pd.cut(
    review_sentiment["sentiment"],
    bins=[-1, -0.1, 0.1, 1],
    labels=["negative", "neutral", "positive"],
)

# Product-level sentiment
product_sentiment = (
    review_sentiment.groupby("product_id")
    .agg(avg_sentiment=("sentiment", "mean"), num_reviews=("review_id", "count"))
    .merge(products[["product_id", "product_name", "category"]], on="product_id")
)
```
]

=== Deliverables
- Category performance table
- Best and worst performing products (by revenue, rating, sentiment)
- Word cloud of review text for positive and negative reviews
- Correlation between rating, sentiment, and revenue

== Phase 6: Visualization and Reporting

#codeblock[
```python
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("seaborn-v0_8-darkgrid")
fig = plt.figure(figsize=(16, 12))

# 1. Revenue trend (top-left)
ax1 = fig.add_subplot(3, 3, 1)
monthly_revenue.plot(ax=ax1, title="Monthly Revenue", color="#1a5276")
ax1.set_ylabel("Revenue ($)")

# 2. Revenue by category (top-right)
ax2 = fig.add_subplot(3, 3, 2)
category_perf["revenue"].plot(ax=ax2, kind="bar", title="Revenue by Category", color="#27ae60")

# 3. Revenue by country (mid-left)
ax3 = fig.add_subplot(3, 3, 3)
country_metrics["revenue"].head(10).plot(ax=ax3, kind="barh", title="Top 10 Countries")

# 4. RFM segments (mid-center)
ax4 = fig.add_subplot(3, 3, 4)
rfm.groupby("total_score").size().plot(ax=ax4, kind="bar", title="RFM Segment Distribution")

# 5. Average order value trend (mid-right)
ax5 = fig.add_subplot(3, 3, 5)
aov = ts.resample("ME")["revenue"].sum() / ts.resample("ME")["order_id"].nunique()
aov.plot(ax=ax5, title="Average Order Value", color="#e67e22")

# 6. Rating distribution (bottom-left)
ax6 = fig.add_subplot(3, 3, 6)
reviews["rating"].value_counts().sort_index().plot(ax=ax6, kind="bar", title="Rating Distribution")

# 7. Cohort heatmap (bottom-center)
ax7 = fig.add_subplot(3, 3, 7)
sns.heatmap(cohort_pct.iloc[:12, :12], ax=ax7, annot=True, fmt=".0f", cmap="Blues")
ax7.set_title("Cohort Retention (%)")

# 8. Monthly seasonality (bottom-right)
ax8 = fig.add_subplot(3, 3, 8)
monthly_pattern.plot(ax=ax8, kind="line", marker="o", title="Monthly Seasonality", color="#8e44ad")

plt.tight_layout()
plt.savefig("capstone_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()
```
]

=== Deliverables
- Executive dashboard with 8–9 panels
- PDF report with all findings
- Executive summary with actionable recommendations

== Final Deliverables

Submit the following:

1. *Jupyter Notebook* — complete analysis with code, comments, and outputs
2. *Python Script* — refactored pipeline that can be re-run
3. *Dashboard* — PNG/PDF of the executive dashboard
4. *Executive Summary* — 1-page PDF with key findings and recommendations
5. *Presentation* — 5-slide deck summarising the analysis

== Evaluation Rubric

| Criteria | Weight | Description |
|---|---|---|
| Data Cleaning | 15% | Correct handling of missing values, duplicates, type conversion |
| Analysis Depth | 25% | Appropriate aggregations, RFM, cohort analysis, time-series |
| Code Quality | 15% | Well-structured, documented, uses pandas best practices |
| Visualizations | 15% | Clear, well-labelled, appropriate chart types |
| Insights | 20% | Actionable business recommendations derived from data |
| Presentation | 10% | Professional layout, clear narrative, polished output |

== Getting Started

1. Generate the synthetic data using the script provided
2. Create a new Jupyter notebook or Python script
3. Follow the six phases sequentially
4. Document your findings as you go
5. Compile the final deliverables

#tip[This capstone is designed to be challenging. Expect to spend 8–16 hours on it. Work methodically, and don't hesitate to revisit earlier chapters if you get stuck.]

Good luck, and congratulations on making it this far. By completing this capstone, you will have demonstrated professional-level proficiency in pandas.

== Summary

The capstone project integrates:

- Data ingestion from multiple sources
- Data cleaning and quality assurance
- Business metric computation (KPIs)
- Time-series analysis and forecasting
- Customer segmentation (RFM + cohort)
- Product and sentiment analysis
- Executive reporting and visualisation

This is the culmination of your 40-day bootcamp. The skills you have built are directly transferable to real-world data analysis roles.
