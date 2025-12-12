import streamlit as st
from backend.auth import verify_admin

st.title("Admin Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if verify_admin(username, password):
        st.session_state["admin"] = True
        st.success("Login successful.")
        st.switch_page("pages/3_Admin_Dashboard.py")
    else:
        st.error("Invalid credentials.")
