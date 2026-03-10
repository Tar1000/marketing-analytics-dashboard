import pandas as pd

def ensure_datetime(df: pd.DataFrame, column: str = "date") -> pd.DataFrame:
    df = df.copy()
    df[column] = pd.to_datetime(df[column], errors="coerce")
    return df

def safe_divide(numerator, denominator):
    return numerator / denominator if denominator else 0.0

def filter_dataframe(
    df: pd.DataFrame,
    start_date=None,
    end_date=None,
    campaigns=None,
    channels=None,
) -> pd.DataFrame:
    filtered = df.copy()

    if start_date is not None:
        filtered = filtered[filtered["date"] >= pd.to_datetime(start_date)]
    if end_date is not None:
        filtered = filtered[filtered["date"] <= pd.to_datetime(end_date)]
    if campaigns:
        filtered = filtered[filtered["campaign_name"].isin(campaigns)]
    if channels:
        filtered = filtered[filtered["channel"].isin(channels)]

    return filtered
