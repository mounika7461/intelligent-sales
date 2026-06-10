import streamlit as st
import pandas as pd
import os
from src.report_generator import create_report

st.title("📄 Business Reports & Export Center")

st.markdown("""
Generate professional business reports from the processed sales data.
Reports can be downloaded in both PDF and Excel formats.
""")

st.divider()

# Dataset Status
if "cleaned_df" in st.session_state:

    df = st.session_state["cleaned_df"]

    st.subheader("📊 Dataset Summary")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Rows", df.shape[0])

    with c2:
        st.metric("Columns", df.shape[1])

    with c3:
        st.metric(
            "Total Revenue",
            f"₹{df['Revenue'].sum():,.0f}"
        )

else:
    st.warning(
        "Please complete Data Preprocessing before generating reports."
    )

st.divider()

# Generate Reports
if st.button("📄 Generate Reports"):

    # Create reports folder automatically
    os.makedirs("reports", exist_ok=True)

    # Generate PDF
    pdf_path = create_report()

    st.success("✅ Reports Generated Successfully")

    # PDF Download
    st.subheader("📥 Download PDF Report")

    with open(pdf_path, "rb") as pdf_file:

        st.download_button(
            label="Download PDF Report",
            data=pdf_file,
            file_name="sales_report.pdf",
            mime="application/pdf"
        )

    # Excel Report
    if "cleaned_df" in st.session_state:

        excel_path = "reports/sales_report.xlsx"

        st.session_state["cleaned_df"].to_excel(
            excel_path,
            index=False
        )

        st.subheader("📊 Download Excel Report")

        with open(excel_path, "rb") as excel_file:

            st.download_button(
                label="Download Excel Report",
                data=excel_file,
                file_name="sales_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        st.info("""
        Report Contents:
        • Sales Dataset
        • Cleaned Records
        • Revenue Information
        • Inventory Information
        • Forecasting Results
        • Business Analytics Data
        """)

    else:

        st.warning(
            "Cleaned dataset not available. Complete Data Preprocessing first."
        )