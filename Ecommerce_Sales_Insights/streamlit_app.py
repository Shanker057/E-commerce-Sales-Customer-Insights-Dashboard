
import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIGURATION
st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="🛒",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}

[data-testid="stSidebar"] {
    background-color: #14213d;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #14213d;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e1e7ef;
}
</style>
""", unsafe_allow_html=True)

# LOAD DATA
@st.cache_data
def load_data():
    df = pd.read_csv(
        "data/processed/ecommerce_merged.csv",
        parse_dates=["order_purchase_timestamp"]
    )

    return df[df["order_status"] == "delivered"].copy()

df = load_data()

# SIDEBAR
st.sidebar.title("🛒 E-Commerce")
st.sidebar.write("Sales & Customer Insights")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Sales Analysis",
        "Customer Insights",
        "Regional Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Data Science Project | 2026")

# COMMON FILTERS
st.sidebar.subheader("Filters")

min_date = df["order_purchase_timestamp"].min().date()
max_date = df["order_purchase_timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Purchase Date",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

categories = sorted(
    df["product_category_name_english"]
    .fillna("Unknown").unique()
)

selected_categories = st.sidebar.multiselect(
    "Product Categories",
    categories,
    default=categories
)

states = sorted(df["customer_state"].dropna().unique())

selected_states = st.sidebar.multiselect(
    "States",
    states,
    default=states
)

# APPLY FILTERS
filtered_df = df.copy()

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["order_purchase_timestamp"].dt.date >= start_date) &
        (filtered_df["order_purchase_timestamp"].dt.date <= end_date)
    ]

filtered_df = filtered_df[
    filtered_df["product_category_name_english"]
    .fillna("Unknown").isin(selected_categories)
]

filtered_df = filtered_df[
    filtered_df["customer_state"].isin(selected_states)
]

# KPI CALCULATIONS
revenue = filtered_df["price"].sum()
orders = filtered_df["order_id"].nunique()
customers = filtered_df["customer_unique_id"].nunique()
aov = revenue / orders if orders else 0

# OVERVIEW PAGE
if page == "Overview":

    st.title("📊 E-Commerce Dashboard")
    st.write("Monitor your business sales and customer performance.")

    st.subheader("Key Performance Indicators")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Revenue", f"R$ {revenue:,.2f}")
    c2.metric("Total Orders", f"{orders:,}")
    c3.metric("Total Customers", f"{customers:,}")
    c4.metric("Average Order Value", f"R$ {aov:,.2f}")

    st.divider()

    st.subheader("Monthly Sales Trend")

    monthly = filtered_df.copy()

    monthly["Month"] = (
        monthly["order_purchase_timestamp"]
        .dt.to_period("M").astype(str)
    )

    monthly = monthly.groupby("Month").agg(
        Revenue=("price", "sum")
    ).reset_index()

    fig = px.line(
        monthly,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Product Categories")

    category = filtered_df.groupby(
        "product_category_name_english"
    )["price"].sum().nlargest(10).reset_index()

    fig = px.bar(
        category,
        x="price",
        y="product_category_name_english",
        orientation="h",
        title="Top Categories by Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

# SALES ANALYSIS PAGE
elif page == "Sales Analysis":

    st.title("📈 Sales Analysis")

    monthly = filtered_df.copy()

    monthly["Month"] = (
        monthly["order_purchase_timestamp"]
        .dt.to_period("M").astype(str)
    )

    monthly = monthly.groupby("Month").agg(
        Revenue=("price", "sum"),
        Orders=("order_id", "nunique")
    ).reset_index()

    st.subheader("Monthly Revenue")

    fig = px.line(
        monthly,
        x="Month",
        y="Revenue",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Revenue by Product Category")

    category = filtered_df.groupby(
        "product_category_name_english"
    )["price"].sum().sort_values(ascending=False).reset_index()

    fig = px.bar(
        category,
        x="product_category_name_english",
        y="price",
        title="Product Category Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(category, use_container_width=True)

# CUSTOMER INSIGHTS PAGE
elif page == "Customer Insights":

    st.title("👥 Customer Insights")

    customer = filtered_df.groupby(
        "customer_unique_id"
    ).agg(
        Total_Spending=("price", "sum"),
        Total_Orders=("order_id", "nunique")
    ).reset_index()

    repeat_customers = customer[
        customer["Total_Orders"] > 1
    ].shape[0]

    one_time_customers = customer[
        customer["Total_Orders"] == 1
    ].shape[0]

    c1, c2 = st.columns(2)

    c1.metric("Repeat Customers", f"{repeat_customers:,}")
    c2.metric("One-Time Customers", f"{one_time_customers:,}")

    fig = px.pie(
        names=["Repeat Customers", "One-Time Customers"],
        values=[repeat_customers, one_time_customers],
        title="Customer Purchase Behaviour"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top 10 Customers")

    top_customers = customer.nlargest(
        10, "Total_Spending"
    )

    st.dataframe(top_customers, use_container_width=True)

    st.subheader("K-Means Customer Segmentation")

    cluster = pd.read_csv(
        "data/processed/kmeans_cluster_summary.csv"
    )

    fig = px.bar(
        cluster,
        x="Cluster",
        y="total_customers",
        color="Cluster",
        title="Customers in Each Cluster"
    )

    st.plotly_chart(fig, use_container_width=True)

# REGIONAL ANALYSIS PAGE
elif page == "Regional Analysis":

    st.title("🌎 Regional Sales Analysis")

    state = filtered_df.groupby(
        "customer_state"
    )["price"].sum().sort_values(ascending=False).reset_index()

    fig = px.bar(
        state,
        x="customer_state",
        y="price",
        title="State-wise Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("State Sales Details")

    st.dataframe(state, use_container_width=True)

# DOWNLOAD SECTION
st.divider()

st.subheader("📥 Download Report")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Sales Dataset",
    data=csv,
    file_name="ecommerce_sales_report.csv",
    mime="text/csv"
)

st.caption("E-Commerce Sales & Customer Insights | Data Science Project")
