import streamlit as st

st.set_page_config(page_title="Data Upload")

st.title("📂 Data Upload")

st.write("Page Loaded Successfully")
import streamlit as st
import pandas as pd

st.title("📂 Data Upload")

# Load sample dataset button
if st.button("Load Sample Dataset"):
    try:
        df = pd.read_csv("data/raw/sample_sales.csv")

        st.session_state["df"] = df

        st.success("Sample Dataset Loaded Successfully")

        st.write("Dataset Preview")
        st.dataframe(df.head())

        st.write("Shape:", df.shape)

    except FileNotFoundError:
        st.error("sample_sales.csv not found in data/raw folder.")

st.markdown("---")

# Upload custom dataset
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.session_state["df"] = df

    st.success("Dataset Uploaded Successfully")

    st.write("Dataset Preview")
    st.dataframe(df.head())

    st.write("Shape:", df.shape)

    st.write("Columns:")
    st.write(list(df.columns))