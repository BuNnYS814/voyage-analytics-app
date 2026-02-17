import streamlit as st

from auth import get_current_user


st.title("👤 User Profile")

user = get_current_user()

st.markdown(f"### Welcome, `{user}`")

st.markdown(
    """
    This is a simple placeholder profile page.
    In a real SaaS product, this would show:

    - Saved routes and preferences
    - Recent predictions
    - Billing / subscription status
    - Account settings
    """
)

with st.expander("Account Settings"):
    st.text_input("Display name", value=user)
    st.selectbox("Preferred cabin class", ["economic", "firstClass", "premium"])
    st.selectbox("Preferred agency", ["FlyingDrops", "CloudFy", "Rainbow", "MakeMyTrip", "Yatra"])
    st.button("Save changes", type="primary")

