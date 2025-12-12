import streamlit as st
from backend.db import get_connection

if "admin" not in st.session_state:
    st.error("Access denied.")
    st.stop()

st.title("Admin Dashboard – Registrations")

conn = get_connection()
rows = conn.execute("SELECT * FROM registrations ORDER BY created_at DESC").fetchall()
conn.close()

st.dataframe(rows)
