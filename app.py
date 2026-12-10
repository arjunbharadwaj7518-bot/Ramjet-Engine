from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Ramjet Unified Dashboard", page_icon="🚀", layout="wide")

# Hide Streamlit's header and padding so the dashboard fills the window.
st.html("""
<style>
header[data-testid="stHeader"], footer { display: none; }
[data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
[data-testid="stElementContainer"]:has(iframe) { height: 100dvh !important; flex: 0 0 100dvh !important; }
iframe { height: 100dvh !important; width: 100% !important; display: block; }
</style>
""")

st.iframe(Path(__file__).parent / "dashboard.html", height=900)
