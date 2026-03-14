import streamlit as st
import sqlite3

def show_alerts(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT alert_type, device, severity, timestamp
    FROM alerts
    ORDER BY timestamp DESC
    LIMIT 10
    """)

    alerts = cursor.fetchall()

    conn.close()

    st.subheader("Recent Security Alerts")

    for alert in alerts:

        st.warning(
            f"{alert[0]} | Device: {alert[1]} | Severity: {alert[2]}"
        )