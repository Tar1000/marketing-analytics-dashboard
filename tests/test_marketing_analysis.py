import pandas as pd
from src.marketing_analysis import performance_funnel

def test_performance_funnel():
    df = pd.DataFrame(
        {
            "impressions": [1000],
            "clicks": [100],
            "engagements": [80],
            "conversions": [12],
        }
    )
    funnel_df = performance_funnel(df)
    assert funnel_df["value"].tolist() == [1000, 100, 80, 12]
