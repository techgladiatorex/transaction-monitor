import sqlite3
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
LIMIT = 500000


class Transaction(BaseModel):
    id: str
    customer_id: str
    amount: int


def get_rows(limit):
    conn = sqlite3.connect("bank.db")
    cur = conn.cursor()
    cur.execute("""
    SELECT t.id, c.name, c.city, t.amount
    FROM transactions t
    JOIN customers c ON t.customer_id = c.customer_id
    WHERE t.amount > ?
    ORDER BY t.amount DESC
    """, (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows


@app.get("/")
def home():
    return {"message": "Transaction API is running"}


@app.get("/flagged")
def flagged(limit: int = LIMIT):
    rows = get_rows(limit)
    return [
        {"id": r[0], "name": r[1], "city": r[2], "amount": r[3]}
        for r in rows
    ]


@app.post("/transactions")
def add_transaction(tx: Transaction):
    conn = sqlite3.connect("bank.db")
    cur = conn.cursor()
    cur.execute(
        "SELECT name, city FROM customers WHERE customer_id = ?",
        (tx.customer_id,),
    )
    customer = cur.fetchone()
    if customer is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Unknown customer_id")

    cur.execute(
        "INSERT INTO transactions VALUES (?, ?, ?)",
        (tx.id, tx.customer_id, tx.amount),
    )
    conn.commit()
    conn.close()

    is_flagged = tx.amount > LIMIT
    alert_sent = False
    if is_flagged:
        try:
            with open("webhook_url.txt") as f:
                url = f.read().strip()
            payload = {
                "id": tx.id,
                "name": customer[0],
                "city": customer[1],
                "amount": tx.amount,
                "status": "flag for review",
            }
            response = requests.post(url, json=payload, timeout=10)
            alert_sent = response.status_code == 200
        except (OSError, requests.exceptions.RequestException):
            alert_sent = False

    return {"id": tx.id, "flagged": is_flagged, "alert_sent": alert_sent}