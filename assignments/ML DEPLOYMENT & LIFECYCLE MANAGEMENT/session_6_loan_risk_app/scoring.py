"""Score a loan application with the trained model (Session 6).

score_application(data) -> {"default_probability": 0.024, "decision": "Approve"}
Decision rule: Approve below 0.30, Review from 0.30 to below 0.60, Reject at 0.60 or more.
"""
import os

import joblib
import pandas as pd

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loan_model.joblib")

# Training column order: the model was trained on exactly this order.
FEATURES = ["monthly_income_inr", "loan_amount_inr", "tenure_months", "credit_score", "existing_emi_inr"]

_model = None


def _get_model():
    """Load loan_model.joblib once, on first use, and keep it."""
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def decide(probability):
    if probability < 0.30:
        return "Approve"
    if probability < 0.60:
        return "Review"
    return "Reject"


def score_application(data):
    """data: dict with the five application fields. Returns default_probability (3 decimals) and decision."""
    row = pd.DataFrame([[data[f] for f in FEATURES]], columns=FEATURES)
    probability = float(_get_model().predict_proba(row)[0, 1])
    return {"default_probability": round(probability, 3), "decision": decide(probability)}
