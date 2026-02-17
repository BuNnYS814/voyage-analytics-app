import streamlit as st

from auth import get_current_user
from hotels import get_hotels_for_place, load_hotels
from utils import format_currency


st.title("🏨 Hotel Recommendations")
st.markdown(
    """
    Discover hotel options that match your destination and budget.
    Recommendations are powered by the same dataset used to train your model.
    """
)

user = get_current_user()

with st.expander("Context", expanded=True):
    if "last_trip" in st.session_state:
        trip = st.session_state["last_trip"]
        st.write(
            f"Using your last searched trip: **{trip['origin']} → {trip['destination']}** "
            f"on `{trip['date']}`."
        )
        default_place = trip["destination"]
    else:
        st.write(
            "No recent trip found in this session. Select a destination below to see hotels."
        )
        hotels_df = load_hotels()
        default_place = sorted(hotels_df["place"].unique())[0]

hotels_df = load_hotels()

places = sorted(hotels_df["place"].unique())
selected_place = st.selectbox("Destination city", places, index=places.index(default_place))
max_budget = st.slider("Max total stay price (USD)", 100.0, 2000.0, 800.0, step=50.0)

results = get_hotels_for_place(selected_place, max_total=max_budget, top_n=6)

if results.empty:
    st.warning("No hotels found for this destination and budget. Try increasing the budget.")
else:
    st.markdown("### Recommended hotels")
    cols = st.columns(3)
    for (_, row), col in zip(results.iterrows(), cols * ((len(results) // 3) + 1)):
        with col:
            st.subheader(row["name"])
            st.caption(row["place"])
            st.write(f"⭐ Nights: **{int(row['days'])}**")
            st.write(f"Nightly rate: {format_currency(float(row['price']))}")
            st.write(f"Total: {format_currency(float(row['total']))}")
            st.button("Save hotel", key=f"hotel_{row.name}")

