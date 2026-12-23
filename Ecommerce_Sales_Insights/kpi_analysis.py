
import pandas as pd

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Convert purchase date
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce"
)

# Select only delivered orders
delivered = df[df["order_status"] == "delivered"].copy()

# Total revenue from product sales
total_revenue = delivered["price"].sum()

# Total delivered orders
total_orders = delivered["order_id"].nunique()

# Total unique customers
total_customers = delivered["customer_unique_id"].nunique()

# Calculate order-level revenue
order_revenue = delivered.groupby("order_id")["price"].sum()

# Average Order Value
average_order_value = order_revenue.mean()

# Count orders placed by each customer
customer_orders = delivered.groupby(
    "customer_unique_id"
)["order_id"].nunique()

# Find repeat customers
repeat_customers = (customer_orders > 1).sum()

# Repeat customer rate
repeat_customer_rate = (
    repeat_customers / total_customers
) * 100

# Display results
print("\n========== E-COMMERCE BUSINESS KPIs ==========")

print(f"Total Revenue: R$ {total_revenue:,.2f}")
print(f"Total Delivered Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Average Order Value: R$ {average_order_value:,.2f}")
print(f"Repeat Customers: {repeat_customers:,}")
print(f"Repeat Customer Rate: {repeat_customer_rate:.2f}%")

print("==============================================")
