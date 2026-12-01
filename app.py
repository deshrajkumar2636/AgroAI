"""AgroAI – AI-Based Smart Crop Disease Detection and Advisory System.

Start with:  streamlit run app.py
"""
import streamlit as st

import config

st.set_page_config(page_title="AgroAI", page_icon="🌿", layout="wide", initial_sidebar_state="expanded")

from database import db  # noqa: E402
from pages import about, chatbot, detection, disease_info, evaluation, history, home  # noqa: E402
from utils.helpers import load_css  # noqa: E402
from utils.i18n import t  # noqa: E402

config.ensure_dirs()
db.init_db()
load_css()

# ---- Sidebar: brand + language -------------------------------------------------
with st.sidebar:
    st.markdown(f'<div class="agro-brand">🌿 {config.APP_NAME}</div>'
                '<div class="agro-brand-sub">Smart crop disease detection &amp; advisory</div>', unsafe_allow_html=True)
    choice = st.radio(t("language", "en"), ["English", "हिन्दी"], horizontal=True, key="lang_choice")
st.session_state["lang"] = "hi" if choice == "हिन्दी" else "en"

# ---- Navigation (7 pages) ------------------------------------------------------
PAGES = {
    "home": st.Page(home.render, title="Home", icon="🏠", url_path="home", default=True),
    "detection": st.Page(detection.render, title="Disease Detection", icon="🔬", url_path="detection"),
    "chatbot": st.Page(chatbot.render, title="AI Crop Assistant", icon="💬", url_path="assistant"),
    "info": st.Page(disease_info.render, title="Disease Information", icon="📚", url_path="diseases"),
    "history": st.Page(history.render, title="Scan History", icon="🗂️", url_path="history"),
    "evaluation": st.Page(evaluation.render, title="Model Evaluation", icon="📈", url_path="evaluation"),
    "about": st.Page(about.render, title="About Project", icon="ℹ️", url_path="about"),
}
st.session_state["_pages"] = PAGES

navigation = st.navigation(list(PAGES.values()), position="sidebar")

with st.sidebar:
    st.divider()
    st.caption("⚠️ " + t("disclaimer"))

navigation.run()
