import streamlit as st

def apply_theme():
    if "theme" not in st.session_state:
        st.session_state.theme="Light"

    theme = st.sidebar.radio("🎨 Theme",["Dark","Light"],
        index=0 if st.session_state.theme=="Dark" else 1)

    st.session_state.theme=theme
    return theme
