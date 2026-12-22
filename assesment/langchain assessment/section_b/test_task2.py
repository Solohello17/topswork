"""Send one complete and one incomplete request to the Task 2 API."""
import requests

URL = "http://127.0.0.1:5000/predict"

for label, payload in [
    ("Complete payload", {"distance_km": 5.2, "num_items": 3, "rain_flag": 1}),
    ("Incomplete payload", {"distance_km": 5.2}),
]:
    try:
        response = requests.post(URL, json=payload, timeout=10)
    except requests.ConnectionError:
        raise SystemExit("API is not running. Start task2_flask_api.py first.")
    print(f"{label}: {payload}")
    print(f"  HTTP {response.status_code}  {response.json()}\n")
