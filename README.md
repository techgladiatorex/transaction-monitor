# Transaction Monitor

A system that flags unusually large transactions and alerts a reviewer by email. All names and amounts are fake, invented for practice.

**Live dashboard:** https://transaction-monitor-rhjrgv8qxkkbmeo3potuia.streamlit.app/
(Free hosting puts unused apps to sleep. If it says asleep, click the wake-up button.)

## The problem
Reviewing large numbers of records by hand is slow, and the risky ones can be missed. This project surfaces them automatically and notifies a person.

## How it works

New transaction -> FastAPI (POST /transactions) -> SQLite database
                                    |
                                    +-> over the limit? -> Make.com webhook -> Gmail alert

Streamlit dashboard <- SQLite database


## Features
- REST API with endpoints to list flagged transactions (adjustable limit) and add new ones
- Database with customers and transactions, joined with SQL
- Dashboard with a limit slider, flagged table and chart
- Automatic email alert for flagged transactions
- Alert script that records network failures instead of crashing
- Automated tests (pytest) using a temporary database and a mocked webhook

## Built with
Python, FastAPI, SQLite, pandas, Streamlit, pytest, Make.com, Git/GitHub

## Run it locally

pip install -r requirements.txt -r requirements-dev.txt
python -m streamlit run app.py
python -m uvicorn api:app --reload
python -m pytest -v

Alerts need a `webhook_url.txt` file containing your own Make.com webhook URL. It is not included in this repository.

## Limits and next steps
- Fake data only; the flag rule is a single threshold
- No authentication on the API
- SQLite is fine for a demo, not for production
- Next: deploy the API, add authentication, move to PostgreSQL