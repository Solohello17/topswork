"""Flask prediction API for the bike price model (Session 3).

Run locally:   python app.py       then open http://127.0.0.1:5000/health
Endpoints:     GET /health   POST /predict   POST /predict_batch
"""
import math
import os

import joblib
import pandas as pd
from flask import Flask, jsonify, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_VERSION = "v1"
MODEL_PATH = os.path.join(BASE_DIR, "models", "bike_price_v1.joblib")

# Training column order: the model was trained on exactly this order.
FEATURES = ["age_years", "km_driven", "engine_cc", "owner_count", "brand_tier"]
MAX_BATCH = 100

app = Flask(__name__)
model = joblib.load(MODEL_PATH)  # loaded once at startup, not on every request


def error(message):
    return jsonify({"error": message}), 400


def validate_listing(data):
    """Return an error message for a bad listing, or None if it is valid."""
    if not isinstance(data, dict):
        return "each listing must be a JSON object"
    for field in FEATURES:
        if field not in data:
            return f"missing field: {field}"
    for field in FEATURES:
        value = data[field]
        # bool is a subclass of int, so reject it separately
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            return f"{field} must be a number"
    if not 0 <= data["age_years"] <= 30:
        return "age_years must be between 0 and 30"
    if data["km_driven"] < 0:
        return "km_driven must not be negative"
    return None


def predict_prices(listings):
    """Predicted prices (whole rupees) for a list of valid listings, in the same order."""
    frame = pd.DataFrame([[row[f] for f in FEATURES] for row in listings], columns=FEATURES)
    return [int(round(p)) for p in model.predict(frame)]


@app.get("/health")
def health():
    return jsonify({"status": "ok", "model_version": MODEL_VERSION})


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)  # None instead of an exception if the body is not JSON
    if data is None:
        return error("request body must be valid JSON")
    message = validate_listing(data)
    if message:
        return error(message)
    price = predict_prices([data])[0]
    return jsonify({"predicted_price_inr": price, "model_version": MODEL_VERSION})


@app.post("/predict_batch")
def predict_batch():
    data = request.get_json(silent=True)
    if data is None:
        return error("request body must be valid JSON")
    if not isinstance(data, list):
        return error("request body must be a JSON list of listings")
    if len(data) == 0:
        return error("list must not be empty")
    if len(data) > MAX_BATCH:
        return error(f"list must have at most {MAX_BATCH} items")
    for i, listing in enumerate(data):
        message = validate_listing(listing)
        if message:
            return error(f"item {i}: {message}")
    return jsonify({"predicted_prices_inr": predict_prices(data), "model_version": MODEL_VERSION})


if __name__ == "__main__":
    app.run(port=5000)
