import streamlit as st

from api_client import get_metrics
from utils import format_currency, format_datetime


st.title("📊 System Analytics")
st.markdown("Live metrics pulled from the production FastAPI backend.")

with st.spinner("Fetching metrics from API..."):
    metrics = get_metrics()

if "error" in metrics:
    st.error(f"API error: {metrics['error']}")
else:
    total_predictions = metrics.get("total_predictions", 0)
    avg_prediction = metrics.get("avg_prediction")
    last_time = metrics.get("last_prediction_time")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Predictions", total_predictions)
    with col2:
        if avg_prediction is not None:
            st.metric("Average Predicted Price", format_currency(float(avg_prediction)))
        else:
            st.metric("Average Predicted Price", "N/A")
    with col3:
        st.metric("Last Prediction Time", format_datetime(last_time))

    st.markdown("---")
    st.caption(
        "These metrics are computed from the `logs/predictions.csv` file maintained by the backend."
    )

