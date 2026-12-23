
import pandas as pd
import plotly.express as px
import os

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Select delivered orders
delivered = df[df["order_status"] == "delivered"].copy()

# State-wise analysis
state_sales = delivered.groupby(
    "customer_state"
).agg(
    total_revenue=("price", "sum"),
    total_orders=("order_id", "nunique"),
    total_customers=("customer_unique_id", "nunique")
).reset_index()

state_sales = state_sales.sort_values(
    by="total_revenue",
    ascending=False
)

# City-wise analysis
city_sales = delivered.groupby(
    ["customer_city", "customer_state"]
).agg(
    total_revenue=("price", "sum"),
    total_orders=("order_id", "nunique")
).reset_index()

city_sales = city_sales.sort_values(
    by="total_revenue",
    ascending=False
)

# Display top states
print("\n========== TOP 10 STATES ==========")
print(state_sales.head(10).to_string(index=False))

# Display top cities
print("\n========== TOP 10 CITIES ==========")
print(city_sales.head(10).to_string(index=False))

# Highest revenue state
print("\n========== HIGHEST REVENUE STATE ==========")
print(state_sales.iloc[0])

# Save analysis files
os.makedirs("data/processed", exist_ok=True)

state_sales.to_csv(
    "data/processed/state_sales_analysis.csv",
    index=False
)

city_sales.to_csv(
    "data/processed/city_sales_analysis.csv",
    index=False
)

# State revenue chart
fig1 = px.bar(
    state_sales.head(10),
    x="customer_state",
    y="total_revenue",
    title="Top 10 States by Revenue",
    labels={
        "customer_state": "State",
        "total_revenue": "Revenue (BRL)"
    }
)

fig1.write_html("state_sales_chart.html")
fig1.show()

# City revenue chart
fig2 = px.bar(
    city_sales.head(10),
    x="customer_city",
    y="total_revenue",
    title="Top 10 Cities by Revenue",
    labels={
        "customer_city": "City",
        "total_revenue": "Revenue (BRL)"
    }
)

fig2.write_html("city_sales_chart.html")
fig2.show()

print("\nRegional analysis completed successfully!")
