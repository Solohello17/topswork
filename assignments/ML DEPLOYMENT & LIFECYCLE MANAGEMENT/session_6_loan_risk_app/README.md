# Loan Risk App

End-to-end project for a fictional NBFC, **Kaveri Finance**: train a default-risk model, score applications through a function, expose it as an API, put a Streamlit form on top and deploy it.

## Live demo
URL: _not deployed yet. Deploy `app.py` from the public `loan_risk_app` repository on Streamlit Community Cloud (free plan), then paste the URL here._

## How it decides
`score_application` returns the default probability (3 decimals) and a decision: **Approve** below 0.30, **Review** from 0.30 to below 0.60, **Reject** at 0.60 or more.

## Three test applications
Inputs are monthly income, loan amount, tenure (months), credit score, existing EMI. Results below come from the saved model and are the same through the function, the API and the Streamlit app (`app_modes_check.txt`). Re-check them on the live URL after deploying.

| # | Monthly income (Rs) | Loan amount (Rs) | Tenure | Credit score | Existing EMI (Rs) | Default probability | Decision |
|---|---|---|---|---|---|---|---|
| 1 | 120,000 | 200,000 | 36 | 780 | 5,000 | 0.024 | Approve |
| 2 | 45,000 | 250,000 | 36 | 600 | 6,000 | 0.344 | Review |
| 3 | 22,000 | 400,000 | 12 | 450 | 9,000 | 0.940 | Reject |

## Project steps: from training to deployment
1. **Train** - `loan_risk_training.ipynb` generates 4,000 applications with `np.random.default_rng(42)`, sets `defaulted` from the given logistic formula, trains `RandomForestClassifier(n_estimators=100, max_depth=6, class_weight="balanced", random_state=42)` on a stratified 80/20 split, prints the classification report (accuracy 0.80, recall for defaulted 0.75, precision 0.63) and saves `loan_model.joblib`.
2. **Score** - `scoring.py`: `score_application(data)` loads the model once and applies the decision thresholds.
3. **API** - `api.py`: FastAPI with a Pydantic-validated `POST /score` that calls `score_application`. Run `uvicorn api:app --port 8000`. In Postman, 120000, 200000, 36, 780, 5000 returns Approve and 22000, 400000, 12, 450, 9000 returns Reject (`loan_risk_api.postman_collection.json`; a Newman run passed 2 requests and 4 assertions). Screenshot to save: `api_postman_test.png`.
4. **App** - `app.py`: Streamlit form with the five inputs. If `API_URL` is set it posts to `/score` with `requests.post`, otherwise it calls `score_application` directly. It shows `st.success`, `st.warning` or `st.error` plus the probability.
5. **Deploy** - push `scoring.py`, `app.py`, `api.py`, `loan_model.joblib` and `requirements.txt` to the public repo `loan_risk_app`, then deploy `app.py` on Streamlit Community Cloud (free plan). `requirements.txt` does not list `fastapi` or `uvicorn` because the deployed app calls `score_application` directly (current Streamlit versions install `uvicorn` themselves as one of their own dependencies, so it can still appear in `pip list`; `fastapi` does not); `scikit-learn` is pinned to the version used for training.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py                                   # direct scoring

pip install -r requirements-dev.txt                    # for the API, tests and notebook
uvicorn api:app --port 8000                            # terminal 1
API_URL=http://127.0.0.1:8000 streamlit run app.py     # terminal 2, scores through the API
python test_loan_risk.py                               # checks
```
