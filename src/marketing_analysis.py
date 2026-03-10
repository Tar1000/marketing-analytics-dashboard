import pandas as pd

def daily_performance(df: pd.DataFrame) -> pd.DataFrame:
    daily = (
        df.groupby("date", as_index=False)[
            ["impressions", "clicks", "engagements", "conversions", "spend", "revenue"]
        ]
        .sum()
        .sort_values("date")
    )
    daily["ctr"] = daily["clicks"] / daily["impressions"]
    daily["conversion_rate"] = daily["conversions"] / daily["clicks"]
    daily["engagement_rate"] = daily["engagements"] / daily["impressions"]
    daily["roas"] = daily["revenue"] / daily["spend"]
    return daily.fillna(0)

def top_campaigns(df: pd.DataFrame, by: str = "revenue", n: int = 5) -> pd.DataFrame:
    grouped = (
        df.groupby("campaign_name", as_index=False)[
            ["impressions", "clicks", "engagements", "conversions", "spend", "revenue"]
        ]
        .sum()
    )
    return grouped.sort_values(by, ascending=False).head(n)

def performance_funnel(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "stage": ["Impressions", "Clicks", "Engagements", "Conversions"],
            "value": [
                df["impressions"].sum(),
                df["clicks"].sum(),
                df["engagements"].sum(),
                df["conversions"].sum(),
            ],
        }
    )

def compare_to_targets(kpis_df: pd.DataFrame, targets_df: pd.DataFrame) -> pd.DataFrame:
    merged = kpis_df.merge(targets_df, on="campaign_name", how="left")
    merged["conversion_gap"] = merged["conversions"] - merged["target_conversions"]
    merged["roas_gap"] = merged["roas"] - merged["target_roas"]
    return merged
