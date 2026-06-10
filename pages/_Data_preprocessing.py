import streamlit as st
import pandas as pd
import plotly.express as px
from src.preprocessing import clean_data

st.title("🧹 Data Preprocessing & Data Quality Analysis")

# Check Dataset
if "df" not in st.session_state:
    st.warning("Please upload or load dataset first.")
    st.stop()

df = st.session_state["df"]

# ================= ORIGINAL DATASET SUMMARY =================

st.subheader("📊 Original Dataset Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

with col3:
    st.metric("Missing Values", int(df.isnull().sum().sum()))

st.divider()

# ================= MISSING VALUES BEFORE CLEANING =================

st.subheader("🔍 Missing Values Before Cleaning")

missing_before = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

st.dataframe(missing_before, use_container_width=True)

duplicates = df.duplicated().sum()

st.info(f"Duplicate Records Found: {duplicates}")

st.divider()

# ================= CLEAN DATA =================

cleaned_df = clean_data(df)

st.session_state["cleaned_df"] = cleaned_df

st.success("✅ Data Cleaned Successfully")

# ================= DATASET COMPARISON =================

st.subheader("📈 Dataset Comparison")

c1, c2 = st.columns(2)

with c1:
    st.metric("Original Rows", df.shape[0])

with c2:
    st.metric("Cleaned Rows", cleaned_df.shape[0])

st.divider()

# ================= MISSING VALUES AFTER CLEANING =================

st.subheader("✔ Missing Values After Cleaning")

missing_after = pd.DataFrame({
    "Column": cleaned_df.columns,
    "Missing Values": cleaned_df.isnull().sum().values
})

st.dataframe(missing_after, use_container_width=True)

# ================= DATA TYPES =================

st.subheader("📋 Data Types")

dtype_df = pd.DataFrame({
    "Column": cleaned_df.columns,
    "Data Type": cleaned_df.dtypes.astype(str).values
})

st.dataframe(dtype_df, use_container_width=True)

st.divider()

# ================= DATA QUALITY SCORE =================

total_cells = cleaned_df.shape[0] * cleaned_df.shape[1]
missing_cells = cleaned_df.isnull().sum().sum()

quality_score = (
    (total_cells - missing_cells)
    / total_cells
) * 100

st.subheader("🏆 Data Quality Score")

st.progress(int(quality_score))

st.metric(
    "Quality Score",
    f"{quality_score:.2f}%"
)

st.divider()

# ================= MISSING VALUES TREND =================

st.subheader("📈 Missing Values Trend")

fig1 = px.line(
    missing_after,
    x="Column",
    y="Missing Values",
    markers=True,
    title="Missing Values Trend by Feature"
)

st.plotly_chart(fig1, use_container_width=True)

# ================= DATA TYPE DISTRIBUTION =================

st.subheader("📊 Data Type Distribution")

dtype_counts = cleaned_df.dtypes.astype(str).value_counts()

dtype_chart = pd.DataFrame({
    "Data Type": dtype_counts.index,
    "Count": dtype_counts.values
})

fig2 = px.pie(
    dtype_chart,
    names="Data Type",
    values="Count",
    hole=0.5,
    title="Data Type Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# ================= OUTLIER ANALYSIS =================

numeric_cols = cleaned_df.select_dtypes(
    include="number"
).columns

if len(numeric_cols) > 0:

    st.subheader("📦 Outlier Analysis")

    selected_col = st.selectbox(
        "Select Numeric Feature",
        numeric_cols
    )

    fig3 = px.box(
        cleaned_df,
        y=selected_col,
        title=f"Outlier Detection - {selected_col}"
    )

    st.plotly_chart(fig3, use_container_width=True)

# ================= CORRELATION HEATMAP =================

numeric_df = cleaned_df.select_dtypes(include="number")

if len(numeric_df.columns) > 1:

    st.subheader("🔥 Correlation Heatmap")

    corr_matrix = numeric_df.corr()

    fig4 = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        title="Feature Correlation Matrix"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ================= FEATURE RELATIONSHIP =================

if len(numeric_cols) >= 2:

    st.subheader("🎯 Feature Relationship Analysis")

    x_col = st.selectbox(
        "Select X Feature",
        numeric_cols,
        key="x_feature"
    )

    y_col = st.selectbox(
        "Select Y Feature",
        numeric_cols,
        index=1,
        key="y_feature"
    )

    fig5 = px.scatter(
        cleaned_df,
        x=x_col,
        y=y_col,
        color=y_col,
        size=y_col,
        title=f"{x_col} vs {y_col}"
    )

    st.plotly_chart(fig5, use_container_width=True)

# ================= REVENUE ANALYSIS =================

if "Revenue" in cleaned_df.columns:

    st.subheader("📉 Revenue Trend Analysis")

    revenue_df = cleaned_df.sort_values(by="Revenue")

    fig6 = px.area(
        revenue_df,
        y="Revenue",
        title="Revenue Distribution Analysis"
    )

    st.plotly_chart(fig6, use_container_width=True)

st.divider()

# ================= CLEANED DATASET =================

st.subheader("📂 Cleaned Dataset Preview")

st.dataframe(
    cleaned_df.head(20),
    use_container_width=True
)

st.write(f"Dataset Shape: {cleaned_df.shape}")

# ================= DOWNLOAD =================

csv = cleaned_df.to_csv(index=False)

st.download_button(
    label="⬇ Download Cleaned Dataset",
    data=csv,
    file_name="cleaned_sales_data.csv",
    mime="text/csv"
)