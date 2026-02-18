import streamlit as st

def apply_styles(theme):
    if theme=="Dark":
        bg, card, text, border = "#0f172a","#1e293b","#ffffff","#334155"
    else:
        bg, card, text, border = "#f8fafc","#ffffff","#0f172a","#cbd5e1"

    st.markdown(f"""
    <style>
    .stApp {{background-color:{bg}; color:{text};}}
    .header {{
        padding:18px;border-radius:10px;
        background:linear-gradient(90deg,#2563eb,#38bdf8);
        color:white;text-align:center;font-size:26px;
        font-weight:bold;margin-bottom:20px;
    }}
    </style>
    """, unsafe_allow_html=True)
