from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st


@st.cache_data
def load_hotels() -> pd.DataFrame:
    """Load hotels dataset shipped with the app."""
    data_path = Path(__file__).parent / "data" / "hotels.csv"
    df = pd.read_csv(data_path)
    # Clean column names a bit
    df.columns = [c.strip() for c in df.columns]
    return df


def get_hotels_for_place(place: str, max_total: float | None = None, top_n: int = 6) -> pd.DataFrame:
    """Return top-N hotels for a given place, optionally filtered by budget."""
    df = load_hotels()
    subset = df[df["place"] == place].copy()
    if max_total is not None:
        subset = subset[subset["total"] <= max_total]
    subset = subset.sort_values("price").head(top_n)
    return subset

