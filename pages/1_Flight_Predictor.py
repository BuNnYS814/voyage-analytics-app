import datetime as dt

import streamlit as st

from api_client import predict_price
from utils import format_currency


st.title("✈️ Flight Price Predictor")
st.markdown("Estimate flight prices in real time using the Voyage Analytics model.")

col1, col2 = st.columns(2)

with col1:
    origin = st.selectbox(
        "Origin",
        ["Recife (PE)", "Florianopolis (SC)", "Delhi", "Mumbai", "Bangalore"],
    )
    destination = st.selectbox(
        "Destination",
        ["Florianopolis (SC)", "Recife (PE)", "Delhi", "Mumbai", "Bangalore"],
    )
    agency = st.selectbox(
        "Agency",
        ["FlyingDrops", "CloudFy", "Rainbow", "MakeMyTrip", "Yatra"],
    )

with col2:
    flight_type = st.selectbox(
        "Flight Type",
        ["economic", "firstClass", "premium"],
        help="These align with the categories used during model training.",
    )
    time = st.slider("Flight Duration (hours)", 0.5, 24.0, 1.76, step=0.25)
    distance = st.number_input("Distance (km)", value=676.53, min_value=1.0)

date = st.date_input("Travel Date", value=dt.date.today())


if st.button("Predict Price", type="primary"):
    payload = {
        "travelCode": 123,
        "userCode": 567,
        "origin": origin,
        "destination": destination,
        "flightType": flight_type,
        "time": float(time),
        "distance": float(distance),
        "agency": agency,
        "date": date.isoformat(),
    }

    with st.spinner("Calling Voyage Analytics API..."):
        result = predict_price(payload)

    if "error" in result:
        st.error(f"API error: {result['error']}")
    elif "predicted_price" in result:
        price_value = float(result["predicted_price"])
        st.success(f"💰 Predicted Price: {format_currency(price_value)}")
        st.caption("Prediction powered by your deployed FastAPI + XGBoost model.")
    else:
        st.warning("Unexpected response from API. Check backend logs on Render.")

