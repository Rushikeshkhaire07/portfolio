from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Rushikesh Khaire — Interactive Portfolio",
    page_icon=":material/deployed_code:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

INDEX_PATH = Path(__file__).resolve().parent / "index.html"


@st.cache_data
def read_portfolio_bytes(file_path: str, modified_ns: int) -> bytes:
    """Read and cache index.html bytes, invalidating automatically on file edit."""
    return Path(file_path).read_bytes()


html_bytes = read_portfolio_bytes(str(INDEX_PATH), INDEX_PATH.stat().st_mtime_ns)

with st.container(horizontal=True, horizontal_alignment="right", vertical_alignment="center"):
    st.download_button(
        "Download HTML",
        data=html_bytes,
        file_name="index.html",
        mime="text/html",
        icon=":material/download:",
        key="download_portfolio_html",
    )
    st.link_button(
        "GitHub profile",
        "https://github.com/Rushikeshkhaire07",
        icon=":material/code:",
    )

st.iframe(
    INDEX_PATH,
    width="stretch",
    height=860,
    alt="Interactive animated portfolio for Rushikesh Khaire",
)
