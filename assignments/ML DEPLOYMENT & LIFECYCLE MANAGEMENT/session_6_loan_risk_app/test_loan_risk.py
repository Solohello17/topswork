"""Checks for scoring.py and api.py. Run: python test_loan_risk.py"""
from fastapi.testclient import TestClient

from api import app
from scoring import decide, score_application

client = TestClient(app)
APPROVE = dict(monthly_income_inr=120000, loan_amount_inr=200000, tenure_months=36, credit_score=780, existing_emi_inr=5000)
REJECT = dict(monthly_income_inr=22000, loan_amount_inr=400000, tenure_months=12, credit_score=450, existing_emi_inr=9000)

# decision thresholds: Approve below 0.30, Review 0.30 to below 0.60, Reject at 0.60 or more
assert [decide(p) for p in (0.0, 0.299, 0.30, 0.599, 0.60, 1.0)] == ["Approve", "Approve", "Review", "Review", "Reject", "Reject"]
print("PASS: decision thresholds")

for name, application, expected in [("120000, 200000, 36, 780, 5000", APPROVE, "Approve"), ("22000, 400000, 12, 450, 9000", REJECT, "Reject")]:
    direct = score_application(application)
    r = client.post("/score", json=application)
    assert r.status_code == 200 and r.json() == direct and direct["decision"] == expected, (r.json(), direct)
    print(f"PASS: {name} -> {expected} {direct}")

assert isinstance(score_application(APPROVE)["default_probability"], float)
r = client.post("/score", json={**APPROVE, "credit_score": 950})
assert r.status_code == 422
r = client.post("/score", json={k: v for k, v in APPROVE.items() if k != "tenure_months"})
assert r.status_code == 422
print("PASS: out-of-range and missing fields give 422")
print("\nAll checks passed")
