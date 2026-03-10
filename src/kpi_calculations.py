import pandas as pd

def calculate_summary_kpis(df: pd.DataFrame) -> dict:
    impressions = df["impressions"].sum()
    clicks = df["clicks"].sum()
    engagements = df["engagements"].sum()
    conversions = df["conversions"].sum()
    spend = df["spend"].sum()
    revenue = df["revenue"].sum()

    return {
        "impressions": impressions,
        "clicks": clicks,
        "engagements": engagements,
        "conversions": conversions,
        "spend": spend,
        "revenue": revenue,
        "ctr": (clicks / impressions) if impressions else 0,
        "engagement_rate": (engagements / impressions) if impressions else 0,
        "conversion_rate": (conversions / clicks) if clicks else 0,
        "cpc": (spend / clicks) if clicks else 0,
        "cpa": (spend / conversions) if conversions else 0,
        "roas": (revenue / spend) if spend else 0,
    }

def kpis_by_campaign(df: pd.DataFrame) -> pd.DataFrame:
    grouped = (
        df.groupby("campaign_name", as_index=False)[
            ["impressions", "clicks", "engagements", "conversions", "spend", "revenue"]
        ]
        .sum()
    )
    grouped["ctr"] = grouped["clicks"] / grouped["impressions"]
    grouped["conversion_rate"] = grouped["conversions"] / grouped["clicks"]
    grouped["engagement_rate"] = grouped["engagements"] / grouped["impressions"]
    grouped["cpc"] = grouped["spend"] / grouped["clicks"]
    grouped["cpa"] = grouped["spend"] / grouped["conversions"]
    grouped["roas"] = grouped["revenue"] / grouped["spend"]
    return grouped.fillna(0).sort_values("revenue", ascending=False)

def kpis_by_channel(df: pd.DataFrame) -> pd.DataFrame:
    grouped = (
        df.groupby("channel", as_index=False)[
            ["impressions", "clicks", "engagements", "conversions", "spend", "revenue"]
        ]
        .sum()
    )
    grouped["ctr"] = grouped["clicks"] / grouped["impressions"]
    grouped["conversion_rate"] = grouped["conversions"] / grouped["clicks"]
    grouped["engagement_rate"] = grouped["engagements"] / grouped["impressions"]
    grouped["cpc"] = grouped["spend"] / grouped["clicks"]
    grouped["cpa"] = grouped["spend"] / grouped["conversions"]
    grouped["roas"] = grouped["revenue"] / grouped["spend"]
    return grouped.fillna(0).sort_values("revenue", ascending=False)
