
import pandas as pd

# Load all datasets
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")
payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")
geolocation = pd.read_csv("data/raw/olist_geolocation_dataset.csv")
category = pd.read_csv("data/raw/product_category_name_translation.csv")

print("All datasets loaded successfully!")


print("\nCUSTOMERS DATA")
print(customers.head())

print("\nORDERS DATA")
print(orders.head())

print("\nPRODUCTS DATA")
print(products.head())



print("\nDATASET SHAPES")

print("Customers:", customers.shape)
print("Orders:", orders.shape)
print("Order Items:", order_items.shape)
print("Products:", products.shape)
print("Sellers:", sellers.shape)
print("Payments:", payments.shape)
print("Reviews:", reviews.shape)
print("Geolocation:", geolocation.shape)
print("Category:", category.shape)



print("\n========== DATASET INFORMATION ==========")

print("\nCUSTOMERS INFORMATION")
print(customers.info())

print("\nORDERS INFORMATION")
print(orders.info())

print("\nORDER ITEMS INFORMATION")
print(order_items.info())

print("\nPRODUCTS INFORMATION")
print(products.info())

print("\nPAYMENTS INFORMATION")
print(payments.info())

print("\nREVIEWS INFORMATION")
print(reviews.info())

print("\nSELLERS INFORMATION")
print(sellers.info())

print("\nGEOLOCATION INFORMATION")
print(geolocation.info())

print("\nCATEGORY INFORMATION")
print(category.info())



print("\n========== MISSING VALUES ==========")

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Products": products,
    "Payments": payments,
    "Reviews": reviews,
    "Sellers": sellers,
    "Geolocation": geolocation,
    "Category": category
}

for name, df in datasets.items():
    print("\n", name)
    print(df.isnull().sum())



print("\n========== DUPLICATE RECORDS ==========")

for name, df in datasets.items():
    print(name, ":", df.duplicated().sum())



print("\n========== REMOVING DUPLICATES ==========")

for name, df in datasets.items():

    before = len(df)

    df.drop_duplicates(inplace=True)

    after = len(df)

    print(name)
    print("Before:", before)
    print("After:", after)
    print("Removed:", before - after)



print("\n========== HANDLING MISSING VALUES ==========")

products["product_category_name"] = (
    products["product_category_name"].fillna("Unknown")
)

reviews["review_comment_message"] = (
    reviews["review_comment_message"].fillna("")
)

print("Missing values handled in selected columns.")



print("\n========== DATE CONVERSION ==========")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:

    orders[col] = pd.to_datetime(
        orders[col],
        errors="coerce"
    )

print("Date columns converted successfully!")


print("\n========== ORDER STATUS ==========")

print(orders["order_status"].value_counts())

# Create a separate dataset for delivered orders
delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

print("\nDelivered orders:", len(delivered_orders))



import os

os.makedirs("data/processed", exist_ok=True)

customers.to_csv(
    "data/processed/customers_cleaned.csv",
    index=False
)

orders.to_csv(
    "data/processed/orders_cleaned.csv",
    index=False
)

products.to_csv(
    "data/processed/products_cleaned.csv",
    index=False
)

order_items.to_csv(
    "data/processed/order_items_cleaned.csv",
    index=False
)

payments.to_csv(
    "data/processed/payments_cleaned.csv",
    index=False
)

reviews.to_csv(
    "data/processed/reviews_cleaned.csv",
    index=False
)

sellers.to_csv(
    "data/processed/sellers_cleaned.csv",
    index=False
)

geolocation.to_csv(
    "data/processed/geolocation_cleaned.csv",
    index=False
)

category.to_csv(
    "data/processed/category_cleaned.csv",
    index=False
)

print("Cleaned datasets saved successfully!")
