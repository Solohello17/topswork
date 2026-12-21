# ML Deployment & Lifecycle Management

Module assignment: six sessions, one folder each.

| # | Topic | Folder | Status |
|---|---|---|---|
| 1 | Introduction to ML Deployment | `session_1_recharge_churn_batch/` | Done (run, outputs saved) |
| 2 | Saving & Loading Models | `session_2_bike_price_api/` | Done (run, outputs saved) |
| 3 | Flask Prediction API | `session_3_flask_prediction_api/` | Done (files in `session_2_bike_price_api/`, tests pass) |
| 4 | FastAPI + Postman Testing | `session_4_fastapi_postman/` | Code + collection done (files in `session_2_bike_price_api/`); Postman screenshot is yours |
| 5 | Cloud Deployment | `session_5_cloud_deployment/` | App + requirements done and tested (files in `session_2_bike_price_api/`); the two deployments are yours |
| 6 | Final End-to-End Project | `session_6_loan_risk_app/` | Code, tests and README done; Postman screenshot and Streamlit deployment are yours |

Sessions 2 to 5 all belong to one GitHub repository, `bike_price_api`, so their files are together in `session_2_bike_price_api/`; the Session 3, 4 and 5 folders only contain a README that points there. Session 1 is its own repository (`recharge_churn_batch`) and Session 6 is its own repository (`loan_risk_app`).

## Still to do by you (needs your accounts or desktop apps)
- Create the public GitHub repositories `recharge_churn_batch`, `bike_price_api` and `loan_risk_app` and copy the matching folder contents in (the model files add about 45 MB to `bike_price_api`, which is under GitHub's limits).
- Postman: run the `error_cases` folder and save `postman_error_cases.png` (Session 4); run the loan API requests and save `api_postman_test.png` (Session 6).
- Deploy on Streamlit Community Cloud (Sessions 5 and 6) and Hugging Face Spaces (Session 5), then paste the live URLs into the READMEs.

## Checked
All notebooks are valid and run without errors with outputs saved; `test_flask_api.py` (17 checks), `test_fastapi_app.py` and `test_loan_risk.py` pass; `bike_load_check.ipynb` confirms the registry MAE; both Postman collections pass in Newman; both Streamlit apps run from a fresh environment built only from their `requirements.txt`. No API keys or secrets are in the module. Never commit API keys or secrets.
