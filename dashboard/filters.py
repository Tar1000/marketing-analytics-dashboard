from src.helpers import filter_dataframe

def apply_dashboard_filters(df, filters: dict):
    return filter_dataframe(
        df=df,
        start_date=filters.get("start_date"),
        end_date=filters.get("end_date"),
        campaigns=filters.get("campaigns"),
        channels=filters.get("channels"),
    )
