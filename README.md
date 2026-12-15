# RADMANFOOD

Persian RTL restaurant ordering platform starter. Frontend: vanilla HTML/CSS/JS. Backend: Django + DRF. Database: PostgreSQL (SQLite fallback for local development).

## Run locally
1. `cd backend && python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` and set values.
4. `python manage.py migrate && python manage.py createsuperuser`
5. `python manage.py runserver`
6. Open `http://127.0.0.1:8000/` (frontend is served by Django).

Do not use real bank details or production secrets in source control. Card-to-card payments remain `pending` until an administrator verifies them.

## Deployment
A `render.yaml` Blueprint is included. Push this repository to a Git provider connected to Render, then create a Blueprint from that repository. Persistent media storage is required before accepting customer-uploaded payment receipts in production.

## Project maturity
This repository is an early starter, not a finished production ordering platform. See [STATUS.md](STATUS.md) for missing features and verification status.
