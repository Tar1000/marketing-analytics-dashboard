import streamlit as st
from dashboard.layout import configure_page, inject_css, show_header
from dashboard.sidebar import render_sidebar_filters
from dashboard.filters import apply_dashboard_filters
from dashboard.metrics import render_summary_metrics
from dashboard.charts import line_chart, bar_chart, pie_chart, funnel_chart
from src.data_loader import load_marketing_data, load_targets_data
from src.data_cleaning import clean_marketing_data
from src.kpi_calculations import calculate_summary_kpis, kpis_by_campaign, kpis_by_channel
from src.marketing_analysis import daily_performance, top_campaigns, performance_funnel, compare_to_targets

@st.cache_data
def get_data():
    return clean_marketing_data(load_marketing_data())

@st.cache_data
def get_targets():
    return load_targets_data()


configure_page("Conversions")
inject_css()
show_header("Conversions", "Track conversion performance and funnel drop-off.")

df = get_data()
filters = render_sidebar_filters(df)
filtered_df = apply_dashboard_filters(df, filters)

summary = calculate_summary_kpis(filtered_df)
funnel_df = performance_funnel(filtered_df)
campaign_df = kpis_by_campaign(filtered_df)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(funnel_chart(funnel_df, "value", "stage", "Performance Funnel"), use_container_width=True)
with col2:
    st.plotly_chart(bar_chart(campaign_df, "campaign_name", "conversion_rate", "Conversion Rate by Campaign"), use_container_width=True)

st.info(
    f"Overall conversion rate: {summary['conversion_rate']:.2%} | "
    f"Cost per acquisition: XAF {summary['cpa']:,.0f}"
)
