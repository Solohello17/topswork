"""FastAPI service for loan scoring (Session 6).

Run locally:  uvicorn api:app --port 8000      docs: http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from scoring import score_application

app = FastAPI(title="Loan Risk API")


class Application(BaseModel):
    monthly_income_inr: int = Field(..., ge=15_000, le=150_000)
    loan_amount_inr: int = Field(..., ge=50_000, le=500_000)
    tenure_months: int = Field(..., ge=12, le=60)
    credit_score: int = Field(..., ge=300, le=900)
    existing_emi_inr: int = Field(..., ge=0, le=30_000)


@app.post("/score")
def score(application: Application):
    return score_application(application.model_dump())
