import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Intelligent Sales Dashboard")

# Check Dataset
if "df" not in st.session_state:
    st.warning("⚠️ Please load a dataset first from Data Upload page.")
    st.stop()

df = st.session_state["df"]

# ==========================
# KPI SECTION
# ==========================

total_revenue = df["Revenue"].sum()
total_units = df["Units_Sold"].sum()
total_inventory = df["Inventory"].sum()
total_customers = df["Customer_ID"].nunique()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "💰 Total Revenue",
        f"₹{total_revenue:,.0f}"
    )

with c2:
    st.metric(
        "📦 Units Sold",
        f"{total_units:,}"
    )

with c3:
    st.metric(
        "🏪 Inventory",
        f"{total_inventory:,}"
    )

with c4:
    st.metric(
        "👥 Customers",
        total_customers
    )

st.divider()

# ==========================
# REVENUE ANALYSIS
# ==========================

col1, col2 = st.columns(2)

with col1:

    revenue_product = (
        df.groupby("Product")["Revenue"]
        .sum()
        .reset_index()
    )

    fig1 = px.bar(
        revenue_product,
        x="Product",
        y="Revenue",
        title="Revenue by Product",
        text_auto=True
    )

    st.plotly_chart(fig1, use_container_width=True)

with col2:

    revenue_region = (
        df.groupby("Region")["Revenue"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        revenue_region,
        names="Region",
        values="Revenue",
        title="Revenue by Region"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ==========================
# INVENTORY ANALYSIS
# ==========================

inventory_product = (
    df.groupby("Product")["Inventory"]
    .mean()
    .reset_index()
)

fig3 = px.bar(
    inventory_product,
    x="Product",
    y="Inventory",
    title="Average Inventory by Product",
    text_auto=True
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ==========================
# TOP SELLING PRODUCTS
# ==========================

st.subheader("🏆 Top Selling Products")

top_products = (
    df.groupby("Product")["Units_Sold"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

st.dataframe(
    top_products,
    use_container_width=True
)

st.divider()

# ==========================
# DATASET OVERVIEW
# ==========================

st.subheader("📂 Dataset Overview")

st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

st.dataframe(
    df.head(10),
    use_container_width=True
)

st.success("Dashboard Loaded Successfully ✅")