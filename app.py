
import streamlit as st

st.set_page_config(page_title="Silicon Risk Intelligence Terminal", layout="wide")

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>Silicon Supply Chain Risk Intelligence Terminal</h1>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("### Modules: Static Correlation Heatmap + Rolling Correlation Panel")
