import streamlit as st
from utils.formatter import format_currency, format_number, format_percentage, format_ratio

def render_summary_metrics(summary: dict):
    cols = st.columns(6)
    metric_map = [
        ("Impressions", format_number(summary["impressions"])),
        ("Clicks", format_number(summary["clicks"])),
        ("Conversions", format_number(summary["conversions"])),
        ("Spend", format_currency(summary["spend"])),
        ("Revenue", format_currency(summary["revenue"])),
        ("ROAS", format_ratio(summary["roas"])),
    ]
    for col, (label, value) in zip(cols, metric_map):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="small-note">{label}</div>
                    <h3>{value}</h3>
                </div>
                """,
                unsafe_allow_html=True,
            )

    cols2 = st.columns(4)
    metric_map_2 = [
        ("CTR", format_percentage(summary["ctr"])),
        ("Engagement Rate", format_percentage(summary["engagement_rate"])),
        ("Conversion Rate", format_percentage(summary["conversion_rate"])),
        ("CPA", format_currency(summary["cpa"])),
    ]
    for col, (label, value) in zip(cols2, metric_map_2):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="small-note">{label}</div>
                    <h4>{value}</h4>
                </div>
                """,
                unsafe_allow_html=True,
            )
