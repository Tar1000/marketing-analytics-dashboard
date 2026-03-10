from pathlib import Path
import streamlit as st
from config.settings import APP_TITLE, APP_ICON, DEFAULT_PAGE_LAYOUT

def configure_page(page_title: str):
    st.set_page_config(page_title=page_title, page_icon=APP_ICON, layout=DEFAULT_PAGE_LAYOUT)

def inject_css():
    css_path = Path("assets/styles.css")
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def show_header(title: str, subtitle: str = ""):
    st.title(title)
    if subtitle:
        st.caption(subtitle)
