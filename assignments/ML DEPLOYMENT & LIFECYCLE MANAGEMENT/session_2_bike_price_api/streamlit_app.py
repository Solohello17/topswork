"""Streamlit app for the bike price model (Session 5).

Run locally:  streamlit run streamlit_app.py
The model file is loaded directly; no Flask or FastAPI server is called.
"""
import os

import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "bike_price_v1.joblib")

# Training column order: the model was trained on exactly this order.
FEATURES = ["age_years", "km_driven", "engine_cc", "owner_count", "brand_tier"]


@st.cache_resource  # load the model file once, not on every rerun
def load_model():
    return joblib.load(MODEL_PATH)


st.set_page_config(page_title="Bike Price Estimator", page_icon="🏍️")
st.title("Used Bike Price Estimator")
st.caption("Sabarmati Motors, Ahmedabad (fictional dealer). Random forest model v1.")

model = load_model()

col1, col2 = st.columns(2)
with col1:
    age_years = st.number_input("Age (years)", min_value=0, max_value=30, value=4, step=1)
    km_driven = st.number_input("Kilometres driven", min_value=0, value=32000, step=1000)
    engine_cc = st.number_input("Engine (cc)", min_value=70, max_value=500, value=150, step=5)
with col2:
    owner_count = st.number_input("Number of owners", min_value=1, max_value=5, value=1, step=1)
    brand_tier = st.number_input("Brand tier (1 to 3)", min_value=1, max_value=3, value=2, step=1)

if st.button("Predict"):
    row = pd.DataFrame(
        [[age_years, km_driven, engine_cc, owner_count, brand_tier]], columns=FEATURES
    )
    price = int(round(model.predict(row)[0]))
    st.metric("Estimated price", f"Rs {price:,}")
