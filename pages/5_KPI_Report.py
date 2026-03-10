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


configure_page("KPI Report")
inject_css()
show_header("KPI Report", "Decision-ready KPI report with target comparison.")

df = get_data()
targets_df = get_targets()
filters = render_sidebar_filters(df)
filtered_df = apply_dashboard_filters(df, filters)

campaign_df = kpis_by_campaign(filtered_df)
comparison_df = compare_to_targets(campaign_df, targets_df)

st.plotly_chart(bar_chart(comparison_df, "campaign_name", "roas", "ROAS by Campaign"), use_container_width=True)

st.markdown("### Target comparison")
st.dataframe(comparison_df, use_container_width=True)

csv = comparison_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download KPI report as CSV",
    data=csv,
    file_name="kpi_report.csv",
    mime="text/csv",
)
