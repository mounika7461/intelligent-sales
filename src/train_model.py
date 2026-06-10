import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

def train(df):

    df = df.copy()

    # Convert Date
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.month
        df["Day"] = df["Date"].dt.day
        df["Year"] = df["Date"].dt.year
        df.drop("Date", axis=1, inplace=True)

    # Convert categorical columns
    categorical_cols = ["Product", "Category", "Region", "Customer_ID"]

    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].astype("category").cat.codes

    # Target
    y = df["Revenue"]

    # Features
    X = df.drop("Revenue", axis=1)

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Models
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            random_state=42
        )
    }

    results = {}

    best_model = None
    best_score = -999

    for name, model in models.items():

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        score = r2_score(y_test, predictions)

        results[name] = round(score, 4)

        if score > best_score:
            best_score = score
            best_model = model

    # Create folder
    os.makedirs("data/models", exist_ok=True)

    # Save best model
    joblib.dump(
        best_model,
        "data/models/best_model.pkl"
    )

    return results