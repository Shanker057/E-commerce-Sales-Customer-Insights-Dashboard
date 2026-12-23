
import pandas as pd

# Load cleaned datasets
customers = pd.read_csv("data/processed/customers_cleaned.csv")
orders = pd.read_csv("data/processed/orders_cleaned.csv")
order_items = pd.read_csv("data/processed/order_items_cleaned.csv")
products = pd.read_csv("data/processed/products_cleaned.csv")
payments = pd.read_csv("data/processed/payments_cleaned.csv")
category = pd.read_csv("data/processed/category_cleaned.csv")

print("All cleaned datasets loaded!")


order_customer = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="inner"
)

print("Orders and Customers merged!")
print(order_customer.head())


order_details = pd.merge(
    order_customer,
    order_items,
    on="order_id",
    how="inner"
)

print("Order items merged!")
print(order_details.shape)


order_details = pd.merge(
    order_details,
    products,
    on="product_id",
    how="left"
)

print("Products merged!")


order_details = pd.merge(
    order_details,
    category,
    on="product_category_name",
    how="left"
)

print("Product categories merged!")


payment_summary = payments.groupby("order_id").agg(
    total_payment=("payment_value", "sum"),
    payment_installments=("payment_installments", "max")
).reset_index()

order_details = pd.merge(
    order_details,
    payment_summary,
    on="order_id",
    how="left"
)

print("Payment information merged!")


order_details["revenue"] = order_details["price"]

print(order_details[
    ["order_id", "product_id", "price", "revenue"]
].head())


print("\nFINAL DATASET INFORMATION")

print(order_details.shape)

print(order_details.head())

print(order_details.columns)

print(order_details.isnull().sum())


order_details.to_csv(
    "data/processed/ecommerce_merged.csv",
    index=False
)

print("Final merged dataset saved successfully!")

# Check dataset information
print("\nDataset Information:")
print(order_details.info())

# Check missing values
print("\nMissing Values:")
print(order_details.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(order_details.duplicated().sum())

# Check order statuses
print("\nOrder Status Count:")
print(order_details["order_status"].value_counts())

# Check number of unique orders and customers
print("\nUnique Orders:", order_details["order_id"].nunique())
print("Unique Customers:", order_details["customer_unique_id"].nunique())

# Check sales amount
print("\nTotal Item Sales:", order_details["price"].sum())