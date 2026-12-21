"""Tests for the Flask API using app.test_client(). Run: python test_flask_api.py > flask_test_log.txt"""
from app import MAX_BATCH, app

client = app.test_client()
passed = 0


def check(name, condition, detail=""):
    global passed
    assert condition, f"FAIL: {name} {detail}"
    passed += 1
    print(f"PASS: {name}")


# Exact input from the task: 4, 32000, 150, 1, 2 in the field order of the model
VALID = {"age_years": 4, "km_driven": 32000, "engine_cc": 150, "owner_count": 1, "brand_tier": 2}

# ---- /health
r = client.get("/health")
check("GET /health returns 200", r.status_code == 200)
check("GET /health body", r.get_json() == {"status": "ok", "model_version": "v1"}, r.get_json())

# ---- /predict: valid input
r = client.post("/predict", json=VALID)
print("POST /predict ->", r.status_code, r.get_json())
check("valid input returns 200", r.status_code == 200)
body = r.get_json()
check("response has predicted_price_inr (int rupees) and model_version",
      isinstance(body["predicted_price_inr"], int) and body["model_version"] == "v1", body)

# ---- /predict: one test per bad-input case, each asserts 400 and a JSON error message
bad_cases = {
    "missing field": {k: v for k, v in VALID.items() if k != "engine_cc"},
    "non-numeric value": {**VALID, "km_driven": "thirty thousand"},
    "age_years above 30": {**VALID, "age_years": 31},
    "age_years below 0": {**VALID, "age_years": -1},
    "negative km_driven": {**VALID, "km_driven": -500},
}
for name, payload in bad_cases.items():
    r = client.post("/predict", json=payload)
    print(f"  {name}: {r.status_code} {r.get_json()}")
    check(f"/predict rejects {name} with 400", r.status_code == 400 and "error" in r.get_json())

r = client.post("/predict", data="this is not json", content_type="text/plain")
print(f"  body that is not JSON: {r.status_code} {r.get_json()}")
check("/predict rejects a body that is not JSON with 400", r.status_code == 400 and "error" in r.get_json())

r = client.post("/predict", json=VALID)
check("valid input still returns 200 after the bad requests", r.status_code == 200)

# ---- /predict_batch
three = [
    VALID,
    {"age_years": 9, "km_driven": 65000, "engine_cc": 110, "owner_count": 2, "brand_tier": 1},
    {"age_years": 1, "km_driven": 6000, "engine_cc": 350, "owner_count": 1, "brand_tier": 3},
]
r = client.post("/predict_batch", json=three)
print("POST /predict_batch ->", r.status_code, r.get_json())
check("/predict_batch with 3 listings returns 200", r.status_code == 200)
batch_prices = r.get_json()["predicted_prices_inr"]
single_prices = [client.post("/predict", json=item).get_json()["predicted_price_inr"] for item in three]
print("  batch:", batch_prices, "| separate /predict:", single_prices)
check("batch result equals three separate /predict results, same order", batch_prices == single_prices)

r = client.post("/predict_batch", json=[])
check("/predict_batch rejects an empty list with 400", r.status_code == 400 and "error" in r.get_json())
r = client.post("/predict_batch", json=[VALID] * (MAX_BATCH + 1))
check("/predict_batch rejects 101 items with 400", r.status_code == 400 and "error" in r.get_json())
r = client.post("/predict_batch", json=[VALID] * MAX_BATCH)
check("/predict_batch accepts exactly 100 items", r.status_code == 200 and len(r.get_json()["predicted_prices_inr"]) == MAX_BATCH)
r = client.post("/predict_batch", json=[VALID, {**VALID, "age_years": 99}])
check("/predict_batch rejects a list with one bad item with 400", r.status_code == 400 and "item 1" in r.get_json()["error"])

print(f"\nAll {passed} checks passed")
