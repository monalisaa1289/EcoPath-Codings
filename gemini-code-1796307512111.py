import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EcoPath-LIVE",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
      .block-container {
        padding-top: 0.5rem;
        padding-bottom: 0.5rem;
        padding-left: 0.75rem;
        padding-right: 0.75rem;
        max-width: 100%;
      }
      header[data-testid="stHeader"] {
        display: none;
      }
      footer {
        display: none;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

base_dir = pathlib.Path(__file__).parent
html_path = base_dir / "index.html"

if html_path.exists():
    html_source = html_path.read_text(encoding="utf-8")
    components.html(html_source, height=960, scrolling=True)
else:
    st.error("index.html not found in the repository root.")