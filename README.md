# Pincode Lookup API

A small FastAPI backend that looks up Indian postal pincodes and returns the city, state and district.

## Features

- `GET /pincode/{pincode}`: look up one pincode
- `POST /pincode/bulk`: look up up to 20 pincodes in one request
- `GET /health`: health check

Pincodes must be exactly 6 digits. Invalid input returns `400`, and unknown pincodes return `404`.

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API in your browser.

## Test

```bash
pytest
```

## Project layout

| File | Purpose |
|---|---|
| `main.py` | Routes and app setup |
| `models.py` | Request and response models, and the `Pincode` type |
| `exceptions.py` | Custom exceptions and error handlers |
| `data.py` | Loads the pincode data at startup |
| `pincodes.csv` | The pincode data (one row per pincode) |
| `test_main.py` | Automated tests |
