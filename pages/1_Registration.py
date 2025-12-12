import streamlit as st
from backend.db import get_connection

st.title("Register for the QA Meetup")

with st.form("registration_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    mobile = st.text_input("Mobile Number")
    message = st.text_area("Message (optional)")

    submitted = st.form_submit_button("Submit")

if submitted:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO registrations (name, email, mobile, message)
        VALUES (?, ?, ?, ?)
    """, (name, email, mobile, message))
    conn.commit()
    conn.close()

    st.success("Registration successful!")
