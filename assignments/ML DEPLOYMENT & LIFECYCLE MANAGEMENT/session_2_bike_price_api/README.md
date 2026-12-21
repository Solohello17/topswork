# Session 2 - Saving & Loading Models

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

## Results from the saved run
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
```

Only load pickle/joblib files you trust, and use the same scikit-learn version that saved them. Submit this folder as the GitHub repository `bike_price_api` (both notebooks, `models/` and the CSV files).
