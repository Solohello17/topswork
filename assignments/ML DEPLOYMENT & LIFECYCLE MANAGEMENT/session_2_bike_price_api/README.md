# Sessions 2 and 3 - `bike_price_api` repository folder

This folder is the `bike_price_api` repository: Session 2 (saving & loading models) and Session 3 (Flask prediction API) both live here, because Session 3's `app.py` loads `models/bike_price_v1.joblib` from Session 2.

Fictional dealer **Sabarmati Motors, Ahmedabad**: predict used two-wheeler prices. Both notebooks are already run (Restart & Run All) with outputs saved.

## Files
| File | What it is |
|---|---|
| `bike_price_model.ipynb` | Task 4 (generate 2,000 listings, train), Task 1 (pickle vs joblib), Task 2 (v1/v2 + registry) |
| `bike_listings.csv` | the 2,000 generated listings (Task 4) |
| `bike_model.pkl`, `bike_model.joblib` | the first model saved with `pickle.dump` and `joblib.dump` (Task 1) |
| `serialization_compare.csv` | file size in KB and load time in ms per format (Task 1) |
| `models/bike_price_v1.joblib`, `models/bike_price_v2.joblib` | two model versions (Task 2) |
| `models/model_registry.json` | file name, parameters, test MAE, training rows and date saved per version (Task 2) |
| `bike_load_check.ipynb` | Task 3: never calls `fit()`; loads the best registry version and verifies its MAE |

## Session 3 - Flask Prediction API
| File | What it is |
|---|---|
| `app.py` | Flask app: loads `models/bike_price_v1.joblib` once at startup; `GET /health`, `POST /predict`, `POST /predict_batch` |
| `test_flask_api.py` | 17 checks using `app.test_client()` (valid input, one test per bad-input case, batch equals 3 separate `/predict` calls) |
| `flask_test_log.txt` | output of `python test_flask_api.py > flask_test_log.txt` |

- `/predict` takes `age_years, km_driven, engine_cc, owner_count, brand_tier` and returns `{"predicted_price_inr": <int rupees>, "model_version": "v1"}`. Exact test input 4, 32000, 150, 1, 2 gives Rs 51,398. The DataFrame is built with `columns=` in the training order.
- `/predict` returns 400 with `{"error": ...}` for a missing field, a non-numeric value (booleans too), `age_years` outside 0 to 30, a negative `km_driven`, or a body that is not JSON (`request.get_json(silent=True)`).
- `/predict_batch` takes a JSON list of 1 to 100 listings and returns `predicted_prices_inr` in the same order; an empty list, more than 100 items, or any bad item gives 400.
- Run locally: `python app.py`, then open http://127.0.0.1:5000/health (`{"status": "ok", "model_version": "v1"}`).

## Session 2 results from the saved run
| | v1 (100 trees, depth 8) | v2 (200 trees, depth 12) |
|---|---|---|
| Test MAE | Rs 2,826.10 | Rs 2,582.72 |
| File size | 4.3 MB | 32 MB |

- Task 4 model (= v1): test MAE Rs 2,826, RMSE Rs 3,616. Both versions use the same 80/20 split (`random_state=42`) and the same 400 test rows.
- Pickle and joblib give identical predictions (`np.array_equal` True). Sizes are almost the same (4335.7 vs 4344.4 KB). Load times are single measurements and vary between runs, so do not read much into them.
- `bike_load_check.ipynb` picks v2 (lowest MAE); recomputed MAE 2582.7214 matches the registry.
- Prices are clipped at a floor of Rs 5,000 so they stay positive; km_driven = age_years x a random 4,000 to 9,000, so new bikes (age 0) have 0 km.

## Run
```bash
pip install -r requirements.txt
jupyter notebook bike_price_model.ipynb      # Restart & Run All, creates everything
jupyter notebook bike_load_check.ipynb       # then this one
python test_flask_api.py > flask_test_log.txt   # Session 3 tests
python app.py                                 # Session 3 server on port 5000
```

Only load pickle/joblib files you trust, and use the same scikit-learn version that saved them. Submit this folder as the GitHub repository `bike_price_api` (both notebooks, `models/` and the CSV files).
