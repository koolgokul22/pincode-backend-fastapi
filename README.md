# Pincode Lookup API

**A FastAPI service that looks up Indian postal pincodes and returns the city, district and state, one at a time or in bulk.**

[![CI](https://github.com/koolgokul22/pincode-backend-fastapi/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/koolgokul22/pincode-backend-fastapi/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic_v2-E92063?logo=pydantic&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)

## Features

- `GET /pincode/{pincode}`: look up one pincode
- `POST /pincode/bulk`: look up up to 20 pincodes in one request, with found and missing lists
- `GET /health`: health check
- Strict validation: a pincode must be exactly 6 digits (`400` otherwise)
- Consistent JSON errors from custom exception handlers (`404` for unknown pincodes)
- Data loaded once at startup from a CSV into an in-memory lookup

## Architecture

```mermaid
flowchart LR
    C["Client"] --> A["FastAPI routes<br/>main.py"]
    A --> V["Pydantic models<br/>validation"]
    A --> H["Exception handlers<br/>400 / 404"]
    A --> D["In-memory dict<br/>data.py"]
    CSV[("pincodes.csv")] -->|loaded at startup| D
```

## Example

```bash
curl http://127.0.0.1:8000/pincode/110001
```

```json
{
  "pincode": "110001",
  "city": "New Delhi",
  "state": "Delhi",
  "district": "Central Delhi"
}
```

Bulk lookup:

```bash
curl -X POST http://127.0.0.1:8000/pincode/bulk \
  -H "Content-Type: application/json" \
  -d '{"pincodes": ["110001", "999999"]}'
```

## Getting started

```bash
git clone https://github.com/koolgokul22/pincode-backend-fastapi.git
cd pincode-backend-fastapi
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API in your browser.

## Tests

```bash
pytest
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Routes and app setup |
| `models.py` | Request and response models, and the `Pincode` type |
| `exceptions.py` | Custom exceptions and error handlers |
| `data.py` | Loads the pincode data at startup |
| `pincodes.csv` | The pincode data (one row per pincode) |
| `test_main.py` | Automated tests |
