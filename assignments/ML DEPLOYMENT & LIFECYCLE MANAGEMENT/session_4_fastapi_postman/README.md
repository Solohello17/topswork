# Session 4 - FastAPI + Postman Testing

The Session 4 files live in the `bike_price_api` repository folder, [`../session_2_bike_price_api/`](../session_2_bike_price_api), next to the model they load:

- `fastapi_app.py` - Pydantic `BikeListing`, `/health`, `/predict`, and the `RequestValidationError` handler (`{"error": "invalid_input", "fields": [...]}`)
- `test_fastapi_app.py` - checks with `TestClient` (price matches the Flask API)
- `bike_price_api.postman_collection.json` - Postman collection with an `error_cases` folder

Still needed from you: run the collection in Postman and save `postman_error_cases.png` (Collection Runner, `error_cases` folder, all four tests passing). See the repo folder's README for details.
