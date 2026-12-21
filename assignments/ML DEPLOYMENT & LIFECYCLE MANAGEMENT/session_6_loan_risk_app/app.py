"""Streamlit loan application form (Session 6).

If the environment variable API_URL is set, the inputs are sent to the /score API with requests.post;
otherwise score_application is called directly.

Run directly:    streamlit run app.py
Run with API:    uvicorn api:app --port 8000     then     API_URL=http://127.0.0.1:8000 streamlit run app.py
"""
import os

import requests
import streamlit as st

from scoring import score_application


def get_score(application):
    api_url = os.environ.get("API_URL")
    if api_url:
        response = requests.post(f"{api_url.rstrip('/')}/score", json=application, timeout=10)
        response.raise_for_status()
        return response.json()
    return score_application(application)


st.set_page_config(page_title="Loan Risk Check", page_icon="💳")
st.title("Kaveri Finance - Loan Risk Check")
st.caption("Fictional NBFC. " + ("Scoring through the API." if os.environ.get("API_URL") else "Scoring locally."))

with st.form("application"):
    monthly_income_inr = st.number_input("Monthly income (Rs)", min_value=15_000, max_value=150_000, value=120_000, step=1000)
    loan_amount_inr = st.number_input("Loan amount (Rs)", min_value=50_000, max_value=500_000, value=200_000, step=5000)
    tenure_months = st.selectbox("Tenure (months)", [12, 24, 36, 48, 60], index=2)
    credit_score = st.number_input("Credit score", min_value=300, max_value=900, value=780, step=1)
    existing_emi_inr = st.number_input("Existing EMI (Rs per month)", min_value=0, max_value=30_000, value=5000, step=500)
    submitted = st.form_submit_button("Check application")

if submitted:
    application = {
        "monthly_income_inr": int(monthly_income_inr),
        "loan_amount_inr": int(loan_amount_inr),
        "tenure_months": int(tenure_months),
        "credit_score": int(credit_score),
        "existing_emi_inr": int(existing_emi_inr),
    }
    try:
        result = get_score(application)
    except Exception as e:
        st.error(f"Could not score the application: {e}")
    else:
        decision, probability = result["decision"], result["default_probability"]
        message = f"Decision: {decision} (default probability {probability:.3f})"
        if decision == "Approve":
            st.success(message)
        elif decision == "Review":
            st.warning(message)
        else:
            st.error(message)
