import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("📈 Sales Forecasting & Predictive Analytics")

# Sample Forecast Values
forecast_revenue = 1250000
growth_rate = 8.2
win_probability = 87
forecast_accuracy = 92.4

# ================= KPI CARDS =================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Next Month Forecast",
        f"₹{forecast_revenue:,.0f}"
    )

with c2:
    st.metric(
        "Growth Rate",
        f"{growth_rate}%"
    )

with c3:
    st.metric(
        "Win Probability",
        f"{win_probability}%"
    )

with c4:
    st.metric(
        "Forecast Accuracy",
        f"{forecast_accuracy}%"
    )

st.divider()

# ================= FORECAST TREND =================

months = [
    "Jan","Feb","Mar","Apr",
    "May","Jun","Jul","Aug",
    "Sep","Oct","Nov","Dec"
]

revenue = [
    850000,900000,940000,980000,
    1020000,1080000,1120000,1160000,
    1200000,1230000,1250000,1280000
]

forecast_df = pd.DataFrame({
    "Month": months,
    "Revenue": revenue
})

fig = px.line(
    forecast_df,
    x="Month",
    y="Revenue",
    markers=True,
    title="Revenue Forecast Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ================= FORECAST TABLE =================

st.subheader("📊 Forecast Details")

st.dataframe(
    forecast_df,
    use_container_width=True
)

# ================= VARIANCE ANALYSIS =================

st.subheader("📉 Variance Analytics")

actual_sales = 1180000
predicted_sales = 1250000

variance = predicted_sales - actual_sales

st.metric(
    "Forecast Variance",
    f"₹{variance:,.0f}"
)

variance_df = pd.DataFrame({
    "Category":["Actual","Predicted"],
    "Sales":[actual_sales,predicted_sales]
})

fig2 = px.bar(
    variance_df,
    x="Category",
    y="Sales",
    title="Actual vs Predicted Sales",
    color="Category"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ================= RISK ALERTS =================

st.subheader("🚨 Dynamic Risk Alerts")

if growth_rate < 5:
    st.error(
        "High Risk: Sales growth below expected threshold."
    )

elif growth_rate < 10:
    st.warning(
        "Medium Risk: Monitor sales performance closely."
    )

else:
    st.success(
        "Low Risk: Forecast indicates healthy growth."
    )

# ================= SCENARIO MODELER =================

st.subheader("🎯 Scenario Modeling")

best_case = forecast_revenue * 1.15
expected_case = forecast_revenue
worst_case = forecast_revenue * 0.85

scenario_df = pd.DataFrame({
    "Scenario":[
        "Best Case",
        "Expected",
        "Worst Case"
    ],
    "Revenue":[
        best_case,
        expected_case,
        worst_case
    ]
})

fig3 = px.bar(
    scenario_df,
    x="Scenario",
    y="Revenue",
    title="Scenario Forecast Analysis"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ================= AI INSIGHTS =================

st.subheader("🤖 AI Forecast Insights")

st.info("""
• Revenue expected to grow steadily over the next quarter.

• Win probability remains above 85%.

• Inventory levels should be increased by 10%.

• Current forecast confidence is high.

• Sales trend indicates positive market demand.
""")