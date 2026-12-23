
import pandas as pd
import plotly.express as px
import os

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Select delivered orders
delivered = df[df["order_status"] == "delivered"].copy()

# Replace missing category names
delivered["product_category_name_english"] = (
    delivered["product_category_name_english"].fillna("Unknown")
)

# Group products by category
category_sales = delivered.groupby(
    "product_category_name_english"
).agg(
    total_revenue=("price", "sum"),
    total_items=("product_id", "count"),
    total_orders=("order_id", "nunique")
).reset_index()

# Sort categories by revenue
category_sales = category_sales.sort_values(
    by="total_revenue",
    ascending=False
)

# Display top 10 categories
print("\n========== TOP 10 PRODUCT CATEGORIES ==========")

print(category_sales.head(10).to_string(index=False))

# Highest revenue category
top_category = category_sales.iloc[0]

print("\nHighest Revenue Category:")
print(top_category)

# Lowest revenue category
lowest_category = category_sales.iloc[-1]

print("\nLowest Revenue Category:")
print(lowest_category)

# Save results
os.makedirs("data/processed", exist_ok=True)

category_sales.to_csv(
    "data/processed/product_category_analysis.csv",
    index=False
)

# Create top 10 category chart
top_10 = category_sales.head(10)

fig = px.bar(
    top_10,
    x="total_revenue",
    y="product_category_name_english",
    orientation="h",
    title="Top 10 Product Categories by Revenue",
    labels={
        "total_revenue": "Revenue (BRL)",
        "product_category_name_english": "Product Category"
    }
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

fig.write_html("product_category_chart.html")

fig.show()

print("\nProduct category analysis completed successfully!")
