import streamlit as st

from auth import get_current_user
from utils import format_currency


st.title("🤖 AI Travel Recommendations")
st.markdown(
    """
    This page simulates how AI-driven travel recommendations could look
    on top of your pricing model. You can later plug this into a real
    recommendation engine or LLM-based service.
    """
)

user = get_current_user()

with st.expander("User context", expanded=True):
    st.write(
        f"Generating mock recommendations for user `{user}` based on recent searches and price sensitivity."
    )

col1, col2, col3 = st.columns(3)

sample_recos = [
    ("Weekend Getaway", "Recife (PE) → Florianopolis (SC)", 1.8, 700.0),
    ("Business Hop", "Mumbai → Bangalore", 2.0, 150.0),
    ("Budget Escape", "Delhi → Goa", 3.5, 120.0),
]

for (title, route, duration, price), col in zip(sample_recos, (col1, col2, col3)):
    with col:
        st.subheader(title)
        st.caption(route)
        st.write(f"Duration: {duration} hours")
        st.write(f"From: {format_currency(price)}")
        st.button(f"Save {title}", key=f"save_{title}")

