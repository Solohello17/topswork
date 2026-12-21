# Sessions 2 to 5 - `bike_price_api` repository folder

This folder is the `bike_price_api` repository: Session 2 (saving & loading models), Session 3 (Flask prediction API), Session 4 (FastAPI + Postman) and Session 5 (Streamlit cloud deployment) all live here, because the APIs load `models/bike_price_v1.joblib` from Session 2.

Fictional dealer **Sabarmati Motors, Ahmedabad**: predict used two-wheeler prices. Both notebooks are already run (Restart & Run All) with outputs saved. The Session 2 section is below the Session 3 to 5 sections.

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

## Session 4 - FastAPI + Postman Testing
| File | What it is |
|---|---|
| `fastapi_app.py` | FastAPI app: Pydantic `BikeListing` (age_years 0 to 30, km_driven >= 0, engine_cc 70 to 500, owner_count 1 to 5, brand_tier 1 to 3, set with `Field(ge=, le=)`), `GET /health`, `POST /predict` using `models/bike_price_v1.joblib` |
| `test_fastapi_app.py` | checks with `TestClient`, including that the price equals the Flask API's price for 4, 32000, 150, 1, 2 (Rs 51,398 in both) |
| `bike_price_api.postman_collection.json` | Postman collection `bike_price_api`: GET `/health`, two valid POST `/predict`, and an `error_cases` folder (wrong path 404, GET `/predict` 405, missing `engine_cc` 422, `km_driven` 'abc' 422), each with `pm.test` scripts |

- A custom handler for `RequestValidationError` makes every 422 return `{"error": "invalid_input", "fields": [...]}` with the names of the bad fields (`err["loc"][-1]`). The two 422 Postman requests check `error` equals `invalid_input` and that `fields` names the bad field.
- Run: `uvicorn fastapi_app:app --reload --port 8000`, then http://127.0.0.1:8000/docs and try 4, 32000, 150, 1, 2.
- Postman: import `bike_price_api.postman_collection.json` (base URL is the collection variable `base_url`, default `http://127.0.0.1:8000`). I ran this collection against the live server with Newman (Postman's command-line runner): 7 requests, 13 assertions, 0 failed.
- **Still to do by you in Postman:** run the collection and the `error_cases` folder in the Collection Runner, save the screenshot as `postman_error_cases.png`, and re-export the collection if you want your own export in the repo.

## Session 5 - Cloud Deployment
| File | What it is |
|---|---|
| `streamlit_app.py` | Streamlit app: loads `models/bike_price_v1.joblib` once with `st.cache_resource`, five number inputs, a Predict button and `st.metric` for the price. Loads the model file directly (no Flask/FastAPI call). |
| `requirements.txt` | only what the app needs: `streamlit`, `pandas`, `joblib`, `scikit-learn==1.10.0` (the version the model was trained with) |
| `requirements-dev.txt` | everything else for the notebooks, Flask, FastAPI and tests |
| `deploy_test_log.txt` | proof that the app runs from a fresh `python -m venv deploy_test_env` using only `requirements.txt` |
| `.gitignore` | includes `deploy_test_env/` |
| `hf_space/README.md` | the Hugging Face Space's own README with the `sdk: streamlit` / `app_file: streamlit_app.py` header |

- Run locally: `streamlit run streamlit_app.py`. Input 4, 32000, 150, 1, 2 shows Rs 51,398, the same as the Flask and FastAPI APIs (checked with Streamlit's `AppTest`).
- Fresh-environment test (also saved in `deploy_test_log.txt`): `python -m venv deploy_test_env`, install only from `requirements.txt`, launch the app inside it. It started, `/_stcore/health` returned `ok`, and Predict showed Rs 51,398.

## Live demo (Streamlit)
URL: _not deployed yet. Deploy `streamlit_app.py` from the public `bike_price_api` repository on Streamlit Community Cloud (free plan), then paste the URL here._

## Live demo (Hugging Face)
URL: _not deployed yet. Create the free public Space `bike_price_space` (Streamlit SDK), upload the files listed in `hf_space/README.md`, then paste the Space URL here._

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
pip install -r requirements-dev.txt
jupyter notebook bike_price_model.ipynb      # Restart & Run All, creates everything
jupyter notebook bike_load_check.ipynb       # then this one
python test_flask_api.py > flask_test_log.txt   # Session 3 tests
python app.py                                 # Session 3 server on port 5000
python test_fastapi_app.py                    # Session 4 checks
streamlit run streamlit_app.py                # Session 5 app
uvicorn fastapi_app:app --reload --port 8000  # Session 4 server
```

Only load pickle/joblib files you trust, and use the same scikit-learn version that saved them. Submit this folder as the GitHub repository `bike_price_api` (both notebooks, `models/` and the CSV files).
