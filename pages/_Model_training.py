import streamlit as st
import pandas as pd
import numpy as np
import os
import joblib
import plotly.express as px

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

st.title("🤖 Model Training & Performance Evaluation")

# ================= CHECK DATA =================

if "cleaned_df" not in st.session_state:
    st.warning("Please complete Data Preprocessing first.")
    st.stop()

df = st.session_state["cleaned_df"].copy()

# ================= PREPROCESSING =================

if "Date" in df.columns:

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["Year"] = df["Date"].dt.year

    df.drop("Date", axis=1, inplace=True)

categorical_cols = [
    "Product",
    "Region",
    "Customer_ID",
    "Category"
]

for col in categorical_cols:

    if col in df.columns:
        df[col] = (
            df[col]
            .astype("category")
            .cat.codes
        )

# ================= FEATURES =================

y = df["Revenue"]

X = df.drop(
    "Revenue",
    axis=1
)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ================= MODEL SELECT =================

st.subheader("⚙ Model Selection")

selected_model = st.selectbox(
    "Choose Machine Learning Algorithm",
    [
        "Random Forest",
        "Decision Tree",
        "Linear Regression"
    ]
)

# ================= TRAIN MODEL =================

if st.button("🚀 Train Model"):

    lr = LinearRegression()

    dt = DecisionTreeRegressor(
        random_state=42
    )

    rf = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    lr.fit(X_train, y_train)
    dt.fit(X_train, y_train)
    rf.fit(X_train, y_train)

    lr_score = r2_score(
        y_test,
        lr.predict(X_test)
    )

    dt_score = r2_score(
        y_test,
        dt.predict(X_test)
    )

    rf_score = r2_score(
        y_test,
        rf.predict(X_test)
    )

    comparison_df = pd.DataFrame({

        "Model": [
            "Linear Regression",
            "Decision Tree",
            "Random Forest"
        ],

        "Accuracy": [
            lr_score,
            dt_score,
            rf_score
        ]
    })

    # ================= SAVE SELECTED MODEL =================

    if selected_model == "Linear Regression":

        model = lr
        selected_score = lr_score

    elif selected_model == "Decision Tree":

        model = dt
        selected_score = dt_score

    else:

        model = rf
        selected_score = rf_score

    os.makedirs(
        "data/models",
        exist_ok=True
    )

    joblib.dump(
        model,
        "data/models/model.pkl"
    )

    # ================= RESULTS =================

    st.success(
        f"{selected_model} Trained Successfully!"
    )

    st.metric(
        "R² Score",
        f"{selected_score:.4f}"
    )

    st.divider()

    # ================= COMPARISON TABLE =================

    st.subheader("📊 Model Comparison")

    st.dataframe(
        comparison_df,
        use_container_width=True
    )

    # ================= BAR CHART =================

    fig = px.bar(
        comparison_df,
        x="Model",
        y="Accuracy",
        text="Accuracy",
        title="Model Accuracy Comparison"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ================= BEST MODEL =================

    best_model = comparison_df.loc[
        comparison_df["Accuracy"].idxmax(),
        "Model"
    ]

    best_accuracy = comparison_df["Accuracy"].max()

    st.success(
        f"🏆 Best Model: {best_model}"
    )

    st.metric(
        "Best Accuracy",
        f"{best_accuracy:.4f}"
    )

    # ================= FEATURE IMPORTANCE =================

    if selected_model == "Random Forest":

        st.subheader(
            "📈 Feature Importance"
        )

        importance_df = pd.DataFrame({

            "Feature":
            X.columns,

            "Importance":
            model.feature_importances_

        })

        importance_df = importance_df.sort_values(
            by="Importance",
            ascending=False
        )

        fig2 = px.bar(
            importance_df,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Feature Importance Analysis"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    st.subheader("📋 Training Summary")

    st.write(
        f"Training Records: {len(X_train)}"
    )

    st.write(
        f"Testing Records: {len(X_test)}"
    )

    st.write(
        f"Features Used: {X.shape[1]}"
    )

    st.write(
        f"Target Variable: Revenue"
    )