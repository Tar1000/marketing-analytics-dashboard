import streamlit as st
from dashboard.layout import configure_page, inject_css, show_header
from src.data_loader import load_marketing_data
from src.data_cleaning import clean_marketing_data
from src.kpi_calculations import calculate_summary_kpis
from dashboard.metrics import render_summary_metrics

configure_page("Marketing Analytics Dashboard")
inject_css()

@st.cache_data
def get_data():
    return clean_marketing_data(load_marketing_data())

df = get_data()
summary = calculate_summary_kpis(df)

show_header(
    "Marketing Analytics Dashboard",
    "Python + Streamlit dashboard for campaign performance, conversions, engagement, and KPI reporting.",
)
render_summary_metrics(summary)

st.markdown("### Dashboard pages")
st.write("Use the left navigation to open Overview, Campaign Performance, Conversions, Engagement Analysis, and KPI Report.")

st.markdown("### Included in this starter project")
st.markdown(
    '''
    - Multipage Streamlit dashboard
    - Sample marketing dataset
    - KPI calculation modules
    - Reusable chart and filter components
    - Tests and README
    '''
)
