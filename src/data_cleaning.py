import pandas as pd
from config.constants import REQUIRED_COLUMNS

NUMERIC_COLUMNS = [
    "impressions",
    "clicks",
    "engagements",
    "conversions",
    "spend",
    "revenue",
]

def clean_marketing_data(df: pd.DataFrame) -> pd.DataFrame:
    working = df.copy()

    missing = [col for col in REQUIRED_COLUMNS if col not in working.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    working["date"] = pd.to_datetime(working["date"], errors="coerce")
    working = working.dropna(subset=["date"])

    for col in NUMERIC_COLUMNS:
        working[col] = pd.to_numeric(working[col], errors="coerce").fillna(0)

    working["campaign_name"] = working["campaign_name"].astype(str).str.strip()
    working["channel"] = working["channel"].astype(str).str.strip()

    # Derived metrics
    working["ctr"] = (working["clicks"] / working["impressions"]).replace([float("inf")], 0).fillna(0)
    working["engagement_rate"] = (working["engagements"] / working["impressions"]).replace([float("inf")], 0).fillna(0)
    working["conversion_rate"] = (working["conversions"] / working["clicks"]).replace([float("inf")], 0).fillna(0)
    working["cpc"] = (working["spend"] / working["clicks"]).replace([float("inf")], 0).fillna(0)
    working["cpa"] = (working["spend"] / working["conversions"]).replace([float("inf")], 0).fillna(0)
    working["roas"] = (working["revenue"] / working["spend"]).replace([float("inf")], 0).fillna(0)

    return working.sort_values("date").reset_index(drop=True)
