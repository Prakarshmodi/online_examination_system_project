import streamlit as st
from views.admin import display_admin_dashboard
from views.user import display_user_dashboard


def display_dashboard():
    """Display dashboard based on user role"""
    if st.session_state.role == "admin":
        display_admin_dashboard()
    else:
        display_user_dashboard()