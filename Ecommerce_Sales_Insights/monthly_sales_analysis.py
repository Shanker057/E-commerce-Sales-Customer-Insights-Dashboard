
import pandas as pd
import plotly.express as px
import os

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Convert date column
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce"
)

# Select delivered orders only
delivered = df[df["order_status"] == "delivered"].copy()

# Calculate monthly sales and orders
monthly_sales = delivered.groupby(
    pd.Grouper(key="order_purchase_timestamp", freq="MS")
).agg(
    monthly_revenue=("price", "sum"),
    monthly_orders=("order_id", "nunique")
).reset_index()

# Remove empty date records
monthly_sales = monthly_sales.dropna(
    subset=["order_purchase_timestamp"]
)

# Find highest and lowest sales months
highest_month = monthly_sales.loc[
    monthly_sales["monthly_revenue"].idxmax()
]

lowest_month = monthly_sales.loc[
    monthly_sales["monthly_revenue"].idxmin()
]

print("\n========== MONTHLY SALES ANALYSIS ==========")

print("\nMonthly Sales:")
print(monthly_sales.to_string(index=False))

print("\nHighest Sales Month:")
print(highest_month)

print("\nLowest Sales Month:")
print(lowest_month)

# Create output folder
os.makedirs("data/processed", exist_ok=True)

# Save monthly results
monthly_sales.to_csv(
    "data/processed/monthly_sales_trend.csv",
    index=False
)

# Create interactive sales graph
fig = px.line(
    monthly_sales,
    x="order_purchase_timestamp",
    y="monthly_revenue",
    title="Monthly E-commerce Sales Trend",
    labels={
        "order_purchase_timestamp": "Month",
        "monthly_revenue": "Revenue (BRL)"
    },
    markers=True
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue (BRL)"
)

# Save interactive graph
fig.write_html("monthly_sales_trend.html")

fig.show()

print("\nMonthly analysis completed successfully!")
