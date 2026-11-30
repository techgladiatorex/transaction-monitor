# Transaction Monitor (synthetic data)

A small dashboard that flags unusually large transactions for review.

**Live demo:** https://transaction-monitor-rhjrgv8qxkkbmeo3potuia.streamlit.app/
(The free host puts apps to sleep when unused. If it says asleep, click the wake-up button.)

## What it does

* Stores customers and transactions in a SQLite database
* Joins the two tables to show who made each transaction
* Lets you move a slider to change the flag limit and see the flagged list and a chart update

## Built with

Python, SQL (SQLite), pandas, Streamlit

## Note

All names and amounts are fake, invented for practice. No real customer data is used.



\## Alerts

`send\_alerts.py` reads flagged transactions from the database and sends each one to a Make.com webhook. A Make scenario then emails an alert with the transaction ID, customer, city and amount.



\- Flow: SQLite -> Python -> webhook -> Make -> Gmail

\- Handles network errors without crashing (it records failures and continues)

\- The webhook URL is stored in a local file that is not in this repository

