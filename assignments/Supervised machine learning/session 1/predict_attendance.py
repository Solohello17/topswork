import json
import numpy as np

with open("fest_model.json") as f:
    model = json.load(f)

students = [(2, 3), (7, 10), (12, 25)]  # (hostel_distance_km, reg_days_before)
col, t, d = model["column"], model["threshold"], model["direction"]
print(f"Model: attended=1 when {col} {d} {t:.3f}")
for km, days in students:
    x = {"hostel_distance_km": km, "reg_days_before": days}[col]
    pred = int(x > t) if d == ">" else int(x < t)
    print(f"({km} km, {days} days) -> {'will attend' if pred else 'will not attend'} ({pred})")
