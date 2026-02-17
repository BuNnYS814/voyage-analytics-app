import streamlit as st

from auth import user_badge


st.set_page_config(
    page_title="Voyage Analytics",
    page_icon="✈️",
    layout="wide",
)

st.sidebar.title("✈️ Voyage Analytics")
st.sidebar.markdown("Travel Intelligence Platform")

st.sidebar.page_link("pages/1_Flight_Predictor.py", label="Flight Predictor")
st.sidebar.page_link("pages/2_Recommendations.py", label="AI Recommendations")
st.sidebar.page_link("pages/3_Profile.py", label="User Profile")
st.sidebar.page_link("pages/4_Analytics.py", label="Analytics")

user_badge()

st.title("Welcome to Voyage Analytics")
st.markdown(
    """
    AI-powered travel decision platform connected to your **Voyage Analytics Pro** backend.

    Use the sidebar to:
    - Predict flight prices in real time
    - Explore personalized travel recommendations
    - View your profile and recent activity
    - Monitor system-level analytics from the production API
    """
)

