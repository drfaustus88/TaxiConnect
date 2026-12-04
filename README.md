# TaxiConnect SA

A mobile-friendly South African minibus taxi route finder.

## Run locally
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Progress
- [x] Flask and SQLite foundation
- [x] Responsive route-search interface
- [x] Route lookup API
- [ ] Verified taxi-rank and route dataset
- [ ] Interactive map
- [ ] Community submissions and moderation

The database starts empty. Taxi routes and fares must be verified locally before being shown as confirmed. Unverified reports must remain clearly labelled.
