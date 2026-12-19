from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Aswath S. — Personal Profile", layout="wide")

html_path = Path(__file__).resolve().parent / "index.html"
html_content = html_path.read_text(encoding="utf-8")
components.html(html_content, height=900, scrolling=True)
