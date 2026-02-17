import datetime as dt

import streamlit as st

from api_client import predict_price
from utils import format_currency, page_header


page_header(
    title="Flight Price Predictor",
    subtitle="Get AI-powered price estimates for your next flight.",
    icon="✈️",
)

with st.container():
    st.markdown('<div class="va-card">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        origin = st.selectbox(
            "Origin",
            [
                "Aracaju (SE)",
                "Brasilia (DF)",
                "Campo Grande (MS)",
                "Florianopolis (SC)",
                "Natal (RN)",
                "Recife (PE)",
                "Rio de Janeiro (RJ)",
                "Salvador (BH)",
                "Sao Paulo (SP)",
            ],
        )
        destination = st.selectbox(
            "Destination",
            [
                "Aracaju (SE)",
                "Brasilia (DF)",
                "Campo Grande (MS)",
                "Florianopolis (SC)",
                "Natal (RN)",
                "Recife (PE)",
                "Rio de Janeiro (RJ)",
                "Salvador (BH)",
                "Sao Paulo (SP)",
            ],
        )
        agency = st.selectbox(
            "Agency",
            ["FlyingDrops", "CloudFy", "Rainbow"],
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

    predict_clicked = st.button("Predict Price", type="primary", use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

if predict_clicked:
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

    # Save context for hotel recommendations page
    st.session_state["last_trip"] = {
        "origin": origin,
        "destination": destination,
        "date": date.isoformat(),
    }

    with st.spinner("Calling Voyage Analytics API..."):
        result = predict_price(payload)

    if "error" in result:
        st.error(f"API error: {result['error']}")
    elif "predicted_price" in result:
        price_value = float(result["predicted_price"])
        st.success(f"💰 Predicted Price: {format_currency(price_value)}")
        st.caption(
            "Prediction powered by your deployed FastAPI + XGBoost model. "
            "Check the Recommendations page for hotel suggestions at your destination."
        )
    else:
        st.warning("Unexpected response from API. Check backend logs on Render.")

