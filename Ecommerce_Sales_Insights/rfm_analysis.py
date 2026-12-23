
import pandas as pd
import os

# Load merged dataset
df = pd.read_csv("data/processed/ecommerce_merged.csv")

# Convert purchase date
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce"
)

# Select delivered orders
delivered = df[
    df["order_status"] == "delivered"
].copy()

# Set reference date
reference_date = (
    delivered["order_purchase_timestamp"].max()
    + pd.Timedelta(days=1)
)

# Calculate RFM values
rfm = delivered.groupby("customer_unique_id").agg(
    Recency=("order_purchase_timestamp",
             lambda x: (reference_date - x.max()).days),

    Frequency=("order_id", "nunique"),

    Monetary=("price", "sum")
).reset_index()

# Create RFM scores
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

# Calculate total RFM score
rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

# Assign customer segments
def customer_segment(score):
    if score >= 10:
        return "Best Customers"
    elif score >= 8:
        return "Loyal Customers"
    elif score >= 6:
        return "Regular Customers"
    else:
        return "Needs Attention"

rfm["Customer_Segment"] = rfm[
    "RFM_Score"
].apply(customer_segment)

# Display results
print("\n========== RFM CUSTOMER ANALYSIS ==========")

print("\nTop 10 Customers:")
print(
    rfm.sort_values(
        by="RFM_Score",
        ascending=False
    ).head(10).to_string(index=False)
)

print("\nCustomer Segment Summary:")
print(
    rfm["Customer_Segment"].value_counts()
)

# Save RFM results
os.makedirs("data/processed", exist_ok=True)

rfm.to_csv(
    "data/processed/rfm_customer_analysis.csv",
    index=False
)

print("\nRFM analysis completed successfully!")
