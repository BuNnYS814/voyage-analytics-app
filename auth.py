import streamlit as st


def get_current_user() -> str:
    """
    Very lightweight placeholder 'auth'.
    In a real app, this would integrate with OAuth or a user DB.
    """
    if "username" not in st.session_state:
        st.session_state["username"] = "demo_user"
    return st.session_state["username"]


def user_badge() -> None:
    """Render a simple user badge in the sidebar."""
    user = get_current_user()
    st.sidebar.markdown(f"**Signed in as:** `{user}`")

