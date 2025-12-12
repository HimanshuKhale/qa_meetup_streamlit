import streamlit as st
from backend.models import init_db

st.set_page_config(page_title="QA Meetup | December Edition", layout="wide")

init_db()  # Ensure tables exist

PRIMARY = "#14B8A6"
TEXT_DARK = "#0F172A"

# --- HERO SECTION ---
st.markdown(f"""
<div style="padding:80px 0;">
    <h1 style="font-size:48px; color:{TEXT_DARK}; font-weight:800;">
        QA Meetup – December Edition
    </h1>
    <p style="font-size:20px; color:{TEXT_DARK}; max-width:600px;">
        A futuristic, bold, and technical meetup for QA professionals.  
        Explore automation, tooling, and real-world QA pain points—then join the movement.
    </p>
    <a href='/Registration' target='_self'>
        <button style="
            background:{PRIMARY};
            padding:14px 28px;
            border:none;
            color:white;
            font-size:18px;
            border-radius:8px;
        ">
        Register Now
        </button>
    </a>
</div>
""", unsafe_allow_html=True)

# --- PAIN POINTS ---
st.subheader("The QA Problems We Are Solving")
cols = st.columns(3)
pain_points = [
    "Fragmented QA processes with no central guidance.",
    "Lack of real-world automation insights.",
    "Difficulty scaling test strategies efficiently."
]
for col, text in zip(cols, pain_points):
    col.markdown(f"""
    <div style="background:white; padding:20px; border-radius:10px; 
         border-left:4px solid {PRIMARY};">
        <p style="color:{TEXT_DARK}; font-size:16px;">{text}</p>
    </div>
    """, unsafe_allow_html=True)

# --- SPEAKERS SECTION ---
st.subheader("Meet the Speakers")
cols = st.columns(3)
speakers = [
    ("Jane Doe", "Automation Architect"),
    ("Ravi Kumar", "Performance Engineering Lead"),
    ("Lisa Wong", "SDET Manager")
]
for col, sp in zip(cols, speakers):
    col.markdown(f"""
    <div style="background:white; padding:20px; border-radius:10px;">
        <h4 style='color:{PRIMARY};'>{sp[0]}</h4>
        <p style='color:{TEXT_DARK};'>{sp[1]}</p>
    </div>
    """, unsafe_allow_html=True)

# --- FINAL CTA ---
st.markdown(f"""
<hr>
<div style="text-align:center; padding:40px 0;">
    <h2 style="color:{TEXT_DARK};">Ready to Join the QA Evolution?</h2>
    <a href='/Registration' target='_self'>
        <button style="
            background:{PRIMARY};
            padding:14px 28px;
            border:none;
            color:white;
            font-size:18px;
            border-radius:8px;
        ">
        Register Now
        </button>
    </a>
</div>
""", unsafe_allow_html=True)
