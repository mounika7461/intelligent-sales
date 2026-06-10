import streamlit as st
import pandas as pd
import plotly.express as px
from src.inventory import calculate_eoq

st.title("📦 Inventory Optimization")

st.subheader("Economic Order Quantity (EOQ) Calculator")

# Inputs
demand = st.number_input(
    "Annual Demand",
    min_value=1.0,
    value=1000.0
)

order_cost = st.number_input(
    "Ordering Cost",
    min_value=1.0,
    value=500.0
)

holding_cost = st.number_input(
    "Holding Cost",
    min_value=1.0,
    value=50.0
)

if st.button("Calculate EOQ"):

    eoq = calculate_eoq(
        demand,
        order_cost,
        holding_cost
    )

    st.success("Inventory Optimization Completed")

    # ================= KPI =================

    st.metric(
        "Optimal EOQ",
        f"{eoq:.2f} Units"
    )

    st.divider()

    # ================= EOQ COMPARISON CHART =================

    chart_df = pd.DataFrame({
        "Category": [
            "Demand",
            "EOQ"
        ],
        "Value": [
            demand,
            eoq
        ]
    })

    fig = px.bar(
        chart_df,
        x="Category",
        y="Value",
        title="Demand vs EOQ Comparison",
        text_auto=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ================= COST ANALYSIS =================

    ordering_cost_total = (demand / eoq) * order_cost
    holding_cost_total = (eoq / 2) * holding_cost

    cost_df = pd.DataFrame({
        "Cost Type": [
            "Ordering Cost",
            "Holding Cost"
        ],
        "Cost": [
            ordering_cost_total,
            holding_cost_total
        ]
    })

    fig2 = px.pie(
        cost_df,
        names="Cost Type",
        values="Cost",
        title="Inventory Cost Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # ================= REORDER POINT =================

    lead_time = 7
    reorder_point = (demand / 365) * lead_time

    st.metric(
        "Recommended Reorder Point",
        f"{reorder_point:.0f} Units"
    )

    # ================= INSIGHTS =================

    st.subheader("📊 Inventory Insights")

    st.info(f"""
    • Optimal order quantity is approximately **{eoq:.0f} units**.

    • Recommended reorder point is **{reorder_point:.0f} units**.

    • Inventory costs are balanced at the EOQ level.

    • Using EOQ can reduce excess inventory and stockout risks.

    • Better inventory planning improves profitability and supply chain efficiency.
    """)