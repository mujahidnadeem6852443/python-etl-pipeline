import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["amount"] = df["amount"].fillna(0)
    df["amount"] = df["amount"].astype(float)

    df["customer"] = df["customer"].str.strip().str.title()
    df["date"] = pd.to_datetime(df["date"])

    df["amount_with_tax"] = df["amount"] * 1.07

    return df
