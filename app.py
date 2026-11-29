import sqlite3
import pandas as pd
import streamlit as st

st.title("Transaction Monitor (synthetic data)")

conn = sqlite3.connect("bank.db")
df = pd.read_sql_query("""
SELECT t.id, c.name, c.city, t.amount
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
""", conn)
conn.close()

limit = st.slider("Flag limit", 100000, 1000000, 500000, 10000)
flagged = df[df["amount"] > limit]

col1, col2 = st.columns(2)
col1.metric("Total transactions", len(df))
col2.metric("Flagged", len(flagged))

st.subheader("Flagged transactions")
st.dataframe(flagged)

st.subheader("Flags per customer")
st.bar_chart(flagged.groupby("name").size())