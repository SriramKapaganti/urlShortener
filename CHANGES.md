# Task 2 – URL Shortener Service: CHANGES.md

## What I Implemented

- POST `/api/shorten`: Accepts long URL, generates short code, returns shortened URL
- GET `/<short_code>`: Redirects to the original long URL and tracks click count
- GET `/api/stats/<short_code>`: Returns original URL, click count, and timestamp
- In-memory data model (`model.py`) to store URLs and metadata
- Utilities (`utils.py`) for URL validation and short code generation
- Refactored code for maintainability using separate modules

---

## Architecture

- **Flask** used to build lightweight REST API
- Used **in-memory dictionary** to store data, as per requirement (no external DB)
- Modular structure: `model.py`, `utils.py`, `main.py`

---

## Assumptions

- Short code length fixed at 6 characters
- No custom aliasing, authentication, or expiration features (not required)
- App is expected to restart with empty memory (since no DB is used)

---

## AI Usage

- Used **ChatGPT** for:
  - Generating utility/helper functions
  - Clarifying error handling and Python module resolution

---

## If I Had More Time

- Add persistent storage (SQLite or JSON file)
- Add tests for all routes using `pytest`
- Improve error response structure and status codes

---

## Run Instructions

```bash
# From root directory
$env:PYTHONPATH="."
python -m flask --app app.main run
