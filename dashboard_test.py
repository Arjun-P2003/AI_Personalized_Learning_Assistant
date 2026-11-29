import streamlit as st
from modules.dashboard import show_dashboard

st.set_page_config(
    page_title="Learning Dashboard Test",
    layout="wide"
)

show_dashboard()
