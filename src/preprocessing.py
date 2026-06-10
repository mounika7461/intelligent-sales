import pandas as pd

def clean_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values in numeric columns
    numeric_cols = df.select_dtypes(include="number").columns

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    return df