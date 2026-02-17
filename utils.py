from datetime import datetime

import streamlit as st


PRIMARY_COLOR = "#2563eb"
BACKGROUND_GRADIENT = "linear-gradient(135deg, #eef2ff, #f9fafb)"
CARD_BG = "#ffffff"


def inject_global_css() -> None:
    """Inject a clean, modern global UI theme."""
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: {BACKGROUND_GRADIENT};
        }}

        /* Center main content a bit and limit width */
        .main > div {{
            padding-top: 2.5rem;
            padding-bottom: 2.5rem;
            max-width: 1120px;
            margin: 0 auto;
        }}

        /* Primary buttons */
        .stButton > button[kind="primary"] {{
            background: {PRIMARY_COLOR};
            color: #ffffff;
            border-radius: 999px;
            padding: 0.6rem 1.6rem;
            border: none;
            font-weight: 600;
        }}

        .stButton > button[kind="primary"]:hover {{
            filter: brightness(0.95);
        }}

        .va-card {{
            background: {CARD_BG};
            padding: 1.8rem 2rem;
            border-radius: 1.25rem;
            box-shadow: 0 18px 40px rgba(15, 23, 42, 0.10);
            border: 1px solid rgba(148, 163, 184, 0.35);
        }}

        .va-page-title {{
            font-size: 1.6rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
            color: #0f172a;
        }}

        .va-page-subtitle {{
            color: #64748b;
            margin-bottom: 1.5rem;
        }}

        /* Form controls */
        .stSelectbox > div > div {{
            background: #f9fafb;
            border-radius: 0.75rem;
            border: 1px solid #e5e7eb;
        }}

        .stDateInput input, .stNumberInput input {{
            background: #f9fafb;
            border-radius: 0.75rem;
            border: 1px solid #e5e7eb;
        }}

        .stSlider > div > div {{
            padding-top: 0.25rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str | None = None, icon: str | None = None) -> None:
    """Render a unified page header."""
    heading = f"{icon} {title}" if icon else title
    st.markdown(f"<div class='va-page-title'>{heading}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div class='va-page-subtitle'>{subtitle}</div>", unsafe_allow_html=True)


def format_currency(value: float) -> str:
    """Format a float as a currency string."""
    return f"${value:,.2f}"


def format_datetime(ts: str | None) -> str:
    """Nicely format an ISO timestamp string."""
    if not ts:
        return "N/A"
    try:
        dt = datetime.fromisoformat(ts)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return ts

