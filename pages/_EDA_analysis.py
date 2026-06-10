import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Exploratory Data Analysis")

if "df" not in st.session_state:
    st.warning("Please load dataset first.")
    st.stop()

df = st.session_state["df"]

st.subheader("Dataset Overview")
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

# Revenue Distribution
st.subheader("💰 Revenue Distribution")

fig = px.histogram(
    df,
    x="Revenue",
    nbins=30,
    title="Revenue Distribution"
)

st.plotly_chart(fig, use_container_width=True)

# Product Revenue
st.subheader("📦 Revenue by Product")

product_rev = df.groupby("Product")["Revenue"].sum().reset_index()

fig = px.bar(
    product_rev,
    x="Product",
    y="Revenue",
    color="Product",
    title="Revenue by Product"
)

st.plotly_chart(fig, use_container_width=True)

# Region Revenue
st.subheader("🌎 Revenue by Region")

region_rev = df.groupby("Region")["Revenue"].sum().reset_index()

fig = px.pie(
    region_rev,
    names="Region",
    values="Revenue",
    title="Revenue by Region"
)

st.plotly_chart(fig, use_container_width=True)

# Correlation Heatmap
st.subheader("🔥 Correlation Analysis")

numeric_df = df.select_dtypes(include="number")

corr = numeric_df.corr()

fig = px.imshow(
    corr,
    text_auto=True,
    aspect="auto",
    title="Correlation Heatmap"
)

st.plotly_chart(fig, use_container_width=True)