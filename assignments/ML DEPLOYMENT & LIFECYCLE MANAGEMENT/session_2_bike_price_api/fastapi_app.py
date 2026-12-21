"""FastAPI prediction API for the bike price model (Session 4).

Run locally:   uvicorn fastapi_app:app --reload --port 8000
Try it:        http://127.0.0.1:8000/docs
Endpoints:     GET /health   POST /predict
"""
import os

import joblib
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_VERSION = "v1"
MODEL_PATH = os.path.join(BASE_DIR, "models", "bike_price_v1.joblib")

# Training column order: the model was trained on exactly this order.
FEATURES = ["age_years", "km_driven", "engine_cc", "owner_count", "brand_tier"]

app = FastAPI(title="Bike Price API", version=MODEL_VERSION)
model = joblib.load(MODEL_PATH)  # loaded once at startup


class BikeListing(BaseModel):
    age_years: float = Field(..., ge=0, le=30)
    km_driven: float = Field(..., ge=0)
    engine_cc: float = Field(..., ge=70, le=500)
    owner_count: int = Field(..., ge=1, le=5)
    brand_tier: int = Field(..., ge=1, le=3)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    """Every 422 becomes {"error": "invalid_input", "fields": [names of the bad fields]}."""
    fields = []
    for err in exc.errors():
        name = str(err["loc"][-1])
        if name not in fields:
            fields.append(name)
    return JSONResponse(status_code=422, content={"error": "invalid_input", "fields": fields})


@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL_VERSION}


@app.post("/predict")
def predict(listing: BikeListing):
    row = pd.DataFrame([[getattr(listing, f) for f in FEATURES]], columns=FEATURES)
    price = int(round(model.predict(row)[0]))
    return {"predicted_price_inr": price, "model_version": MODEL_VERSION}
