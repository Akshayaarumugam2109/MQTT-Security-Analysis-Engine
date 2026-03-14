import streamlit as st
import sqlite3

def vulnerabilities(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT alert_type, device
    FROM alerts
    WHERE alert_type LIKE '%Weak%'
    """)

    rows = cursor.fetchall()

    conn.close()

    st.subheader("Detected Vulnerabilities")

    for row in rows:
        st.error(f"{row[0]} on {row[1]}")