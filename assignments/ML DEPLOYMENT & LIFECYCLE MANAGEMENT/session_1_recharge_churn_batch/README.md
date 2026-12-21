# Session 1 - Introduction to ML Deployment

Fictional operator **Zingo Mobile**: predict prepaid recharge churn and score customers in batch. Everything is in `recharge_churn_deploy.ipynb` (already run with Restart & Run All; outputs are saved in the notebook).

## Tasks
1. Generate 5,000 customers (monthly_recharge_inr, data_gb_used, calls_minutes, tenure_months, complaints_last_3m, days_since_last_recharge), set `churned` with the given probability formula, train `RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)` on a stratified 80/20 split, print accuracy, churn recall and F1.
2. `predict_one(record)`: one dict in, churn probability out. Times 500 customers one by one vs one `predict_proba` call and checks `np.allclose`.
3. Score 10,000 new customers (`default_rng(7)`, IDs C00001 to C10000) in one `predict_proba` call and save `churn_batch_scores.csv` (customer_id, churn_probability to 3 decimals, risk_band High >= 0.6, Medium >= 0.3, else Low).
4. `validate_request(record)` returns `(True, '')` or `(False, message)`; `predict_one` raises `ValueError` with that message. 6 bad dicts and 2 good dicts are tested in one cell.

## Results from the saved run
| | |
|---|---|
| Churn rate in generated data | 35.3% |
| Accuracy / churn recall / F1 | 0.678 / 0.312 / 0.406 |
| Loop vs one batch call (500 rows) | 3.04 s vs 0.0096 s, about 317x faster, same probabilities |
| Risk bands (10,000 customers) | High 586, Medium 5266, Low 4148 |
| Validation | 6 bad records rejected, 2 good accepted |

Churn recall is low because churn is the minority class and the signal in the generated data is noisy (the random label noise caps what any model can learn). The numbers are reported as they came out; timings vary a little between machines.

## Run
```bash
pip install -r requirements.txt
jupyter notebook recharge_churn_deploy.ipynb     # Restart & Run All
```

No API key or secrets are needed. Submit this folder as the GitHub repository `recharge_churn_batch` (notebook + `churn_batch_scores.csv`).
