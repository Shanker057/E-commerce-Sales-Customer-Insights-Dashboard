
import pandas as pd
import plotly.express as px
import os

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Select delivered orders
delivered = df[df["order_status"] == "delivered"].copy()

# Calculate customer-level information
customer_analysis = delivered.groupby(
    "customer_unique_id"
).agg(
    total_spending=("price", "sum"),
    total_orders=("order_id", "nunique"),
    total_items=("product_id", "count"),
    customer_city=("customer_city", "first"),
    customer_state=("customer_state", "first")
).reset_index()

# Sort customers by spending
customer_analysis = customer_analysis.sort_values(
    by="total_spending",
    ascending=False
)

# Display top 10 customers
print("\n========== TOP 10 VALUABLE CUSTOMERS ==========")

print(customer_analysis.head(10).to_string(index=False))

# Calculate repeat and one-time customers
repeat_customers = (
    customer_analysis["total_orders"] > 1
).sum()

one_time_customers = (
    customer_analysis["total_orders"] == 1
).sum()

total_customers = len(customer_analysis)

print("\n========== CUSTOMER SUMMARY ==========")

print("Total Customers:", total_customers)
print("Repeat Customers:", repeat_customers)
print("One-Time Customers:", one_time_customers)

print(
    "Repeat Customer Percentage:",
    round((repeat_customers / total_customers) * 100, 2),
    "%"
)

# Save customer analysis
os.makedirs("data/processed", exist_ok=True)

customer_analysis.to_csv(
    "data/processed/customer_analysis.csv",
    index=False
)

# Create top 10 customer chart
top_10 = customer_analysis.head(10)

fig = px.bar(
    top_10,
    x="customer_unique_id",
    y="total_spending",
    title="Top 10 Customers by Total Spending",
    labels={
        "customer_unique_id": "Customer ID",
        "total_spending": "Total Spending (BRL)"
    }
)

fig.update_layout(
    xaxis_title="Customer ID",
    yaxis_title="Total Spending (BRL)"
)

fig.write_html("top_customers_chart.html")

fig.show()

# Create customer type chart
customer_types = pd.DataFrame({
    "Customer Type": ["Repeat Customers", "One-Time Customers"],
    "Number of Customers": [
        repeat_customers,
        one_time_customers
    ]
})

fig2 = px.pie(
    customer_types,
    names="Customer Type",
    values="Number of Customers",
    title="Repeat vs One-Time Customers"
)

fig2.write_html("customer_type_chart.html")

fig2.show()

print("\nCustomer analysis completed successfully!")
