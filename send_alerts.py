import sqlite3
import requests

with open("webhook_url.txt") as f:
    url = f.read().strip()

LIMIT = 500000

conn = sqlite3.connect("bank.db")
cur = conn.cursor()
cur.execute("""
SELECT t.id, c.name, c.city, t.amount
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
WHERE t.amount > ?
ORDER BY t.amount DESC
""", (LIMIT,))
rows = cur.fetchall()
conn.close()

sent = 0
failed = 0
for tid, name, city, amount in rows:
    payload = {
        "id": tid,
        "name": name,
        "city": city,
        "amount": amount,
        "status": "flag for review",
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print(tid, "sent")
            sent = sent + 1
        else:
            print(tid, "problem:", response.status_code)
            failed = failed + 1
    except requests.exceptions.RequestException as error:
        print(tid, "FAILED:", error)
        failed = failed + 1

print("Alerts sent:", sent, "| failed:", failed)