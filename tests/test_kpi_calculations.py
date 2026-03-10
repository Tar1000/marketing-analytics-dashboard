import pandas as pd
from src.kpi_calculations import calculate_summary_kpis

def test_calculate_summary_kpis():
    df = pd.DataFrame(
        {
            "impressions": [1000, 2000],
            "clicks": [100, 150],
            "engagements": [200, 250],
            "conversions": [10, 15],
            "spend": [5000, 7000],
            "revenue": [15000, 24000],
        }
    )
    summary = calculate_summary_kpis(df)
    assert summary["impressions"] == 3000
    assert summary["clicks"] == 250
    assert round(summary["roas"], 2) == 3.25
