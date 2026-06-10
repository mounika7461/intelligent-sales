import streamlit as st
import pandas as pd
import os

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Intelligent Sales Forecasting System",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= LOAD SAMPLE DATA =================

if "df" not in st.session_state:

    sample_file = "data/raw/sample_sales.csv"

    if os.path.exists(sample_file):
        st.session_state["df"] = pd.read_csv(sample_file)

# ================= HERO SECTION =================

st.markdown("""
<div style="
background: linear-gradient(90deg,#0f172a,#1e293b,#334155);
padding:35px;
border-radius:18px;
color:white;
box-shadow:0px 4px 20px rgba(0,0,0,0.2);
">

<h1 style="margin-bottom:5px;">
📈 Intelligent Sales Forecasting System
</h1>

<p style="font-size:18px;">
AI-Powered Sales Analytics, Forecasting and Inventory Optimization
</p>

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ================= WELCOME SECTION =================

col1, col2 = st.columns([2, 1])

with col1:

    st.subheader("Welcome")

    st.write("""
This platform helps organizations analyze historical sales data,
forecast future revenue, optimize inventory levels, and generate
business reports from a single interactive dashboard.

The system uses machine learning algorithms and data analytics
techniques to support data-driven decision making.
""")

with col2:

    st.subheader("Quick Start")

    st.markdown("""
1. Data Upload

2. Data Preprocessing

3. EDA Analysis

4. Model Training

5. Sales Forecasting

6. Inventory Optimization

7. Reports

8. Dashboard
""")

st.divider()

# ================= KPI SECTION =================

if "df" in st.session_state:

    df = st.session_state["df"]

    total_revenue = int(df["Revenue"].sum())
    total_units = int(df["Units_Sold"].sum())
    total_inventory = int(df["Inventory"].sum())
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

# ================= MODULE CARDS =================

st.subheader("System Modules")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.info("""
### 📊 Analytics

Interactive charts,
visualizations and
business insights.
""")

with m2:
    st.info("""
### 📈 Forecasting

Predict future sales
using machine learning
models.
""")

with m3:
    st.info("""
### 📦 Inventory

Optimize stock levels
and reduce shortages.
""")

with m4:
    st.info("""
### 📄 Reports

Generate automated
business reports.
""")

st.divider()

# ================= BENEFITS =================

st.subheader("Business Benefits")

b1, b2 = st.columns(2)

with b1:
    st.markdown("""
✅ Improve Forecast Accuracy

✅ Reduce Inventory Costs

✅ Prevent Stock-Out Situations

✅ Optimize Reorder Levels
""")

with b2:
    st.markdown("""
✅ Increase Profitability

✅ Improve Supply Chain Efficiency

✅ Data-Driven Decision Making

✅ Generate Business Insights
""")

st.divider()

# ================= DATA PREVIEW =================

if "df" in st.session_state:

    st.subheader("📂 Loaded Dataset")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Rows:", df.shape[0])

    with col2:
        st.write("Columns:", df.shape[1])

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

else:

    st.warning(
        "No dataset loaded. Open Data Upload page and load sample data."
    )

st.success("👈 Use the sidebar to navigate through the project modules.")