import sqlite3
import pandas as pd
import streamlit as st

st.title("Credit Risk Portfolio")

conn = sqlite3.connect("credit_risk_portfolio.db")

tables = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table'", conn
)["name"].tolist()

table = st.selectbox("Choose a table", tables)
df = pd.read_sql(f"SELECT * FROM {table} LIMIT 100", conn)
st.dataframe(df)
