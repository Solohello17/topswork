"""Section B, Task 2: Flask API for delivery time predictions.

Run task1_delivery_model.py first, then:  python task2_flask_api.py
"""
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request

FEATURES = ["distance_km", "num_items", "rain_flag"]

app = Flask(__name__)
# Loaded once at startup and kept in memory
model = joblib.load(Path(__file__).with_name("delivery_model.joblib"))


@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Body must be a JSON object."), 400

    missing = [f for f in FEATURES if data.get(f) is None]
    if missing:
        return jsonify(error=f"Missing required field(s): {', '.join(missing)}"), 400

    try:
        row = [float(data[f]) for f in FEATURES]
    except (TypeError, ValueError):
        return jsonify(error="All fields must be numbers."), 400

    pred = model.predict(pd.DataFrame([row], columns=FEATURES))[0]
    return jsonify(predicted_delivery_time_min=round(float(pred), 1)), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
