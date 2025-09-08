import streamlit as st
from pathlib import Path
from streamlit.components.v1 import html

st.set_page_config(page_title="Ovum Hosur — Map", layout="wide")
st.markdown("### Ovum Hosur — Interactive Map")
st.caption("All layers embedded. Pan, zoom, and toggle overlays from the control box.")

# Read bundled HTML and embed
html_path = Path(__file__).with_name("index.html")
content = html_path.read_text(encoding="utf-8")
html(content, height=800, scrolling=True)
