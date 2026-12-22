"""Section B, Task 1: save and load a delivery time predictor."""
import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

MODEL_PATH = Path(__file__).with_name("delivery_model.joblib")
FEATURES = ["distance_km", "num_items", "rain_flag"]

# Dummy data: 200 orders
rng = np.random.default_rng(42)
n = 200
df = pd.DataFrame({
    "distance_km": rng.uniform(0.5, 15, n).round(2),
    "num_items": rng.integers(1, 9, n),
    "rain_flag": rng.integers(0, 2, n),
})
df["delivery_time_min"] = (
    10 + 3.0 * df["distance_km"] + 1.5 * df["num_items"]
    + 8.0 * df["rain_flag"] + rng.normal(0, 3, n)
).round(1)

X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df["delivery_time_min"], test_size=0.2, random_state=42)

model = LinearRegression().fit(X_train, y_train)
rmse = np.sqrt(mean_squared_error(y_test, model.predict(X_test)))
print(f"Rows: {len(df)}  train: {len(X_train)}  test: {len(X_test)}")
print(f"Test RMSE: {rmse:.2f} minutes")

joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH.name} "
      f"({os.path.getsize(MODEL_PATH) / 1024:.2f} KB)")

# Reload and compare on one new order
reloaded = joblib.load(MODEL_PATH)
sample = pd.DataFrame([[5.2, 3, 1]], columns=FEATURES)
original_pred = model.predict(sample)[0]
reloaded_pred = reloaded.predict(sample)[0]
print(f"Original: {original_pred:.4f}  Reloaded: {reloaded_pred:.4f}")

try:
    assert np.isclose(original_pred, reloaded_pred, rtol=0, atol=1e-9)
    print("PASS")
except AssertionError:
    print("FAIL")
