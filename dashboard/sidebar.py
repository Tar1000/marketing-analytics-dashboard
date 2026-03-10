import streamlit as st

def render_sidebar_filters(df):
    st.sidebar.header("Filters")

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    all_campaigns = sorted(df["campaign_name"].dropna().unique().tolist())
    all_channels = sorted(df["channel"].dropna().unique().tolist())

    selected_campaigns = st.sidebar.multiselect(
        "Campaigns",
        options=all_campaigns,
        default=all_campaigns,
    )
    selected_channels = st.sidebar.multiselect(
        "Channels",
        options=all_channels,
        default=all_channels,
    )

    if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
        start_date, end_date = selected_dates
    else:
        start_date = end_date = selected_dates

    return {
        "start_date": start_date,
        "end_date": end_date,
        "campaigns": selected_campaigns,
        "channels": selected_channels,
    }
