"""Quick checks for fastapi_app.py with TestClient. Run: python test_fastapi_app.py"""
from fastapi.testclient import TestClient

import app as flask_app
from fastapi_app import app

client = TestClient(app)
VALID = {"age_years": 4, "km_driven": 32000, "engine_cc": 150, "owner_count": 1, "brand_tier": 2}

r = client.get("/health")
assert r.status_code == 200 and r.json() == {"status": "ok", "model_version": "v1"}
print("PASS: /health")

r = client.post("/predict", json=VALID)
assert r.status_code == 200
fastapi_price = r.json()["predicted_price_inr"]
flask_price = flask_app.app.test_client().post("/predict", json=VALID).get_json()["predicted_price_inr"]
print(f"FastAPI price {fastapi_price} | Flask price {flask_price}")
assert fastapi_price == flask_price
print("PASS: FastAPI price matches the Flask API's price for 4, 32000, 150, 1, 2")

r = client.post("/predict", json={k: v for k, v in VALID.items() if k != "engine_cc"})
assert r.status_code == 422 and r.json() == {"error": "invalid_input", "fields": ["engine_cc"]}, r.json()
print("PASS: missing engine_cc ->", r.json())

r = client.post("/predict", json={**VALID, "km_driven": "abc"})
assert r.status_code == 422 and r.json() == {"error": "invalid_input", "fields": ["km_driven"]}, r.json()
print("PASS: km_driven 'abc' ->", r.json())

r = client.post("/predict", json={**VALID, "age_years": 31, "brand_tier": 4})
assert r.status_code == 422 and r.json()["fields"] == ["age_years", "brand_tier"], r.json()
print("PASS: two bad fields ->", r.json())

assert client.get("/predicts").status_code == 404 and client.get("/predict").status_code == 405
print("PASS: /predicts is 404, GET /predict is 405")
print("\nAll checks passed")
