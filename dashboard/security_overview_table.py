import streamlit as st
import sqlite3
import pandas as pd

def security_overview(db):

    conn = sqlite3.connect(db)

    df = pd.read_sql_query(
        "SELECT * FROM alerts ORDER BY timestamp DESC LIMIT 10",
        conn
    )

    conn.close()

    st.subheader("Security Overview")

    st.dataframe(df)