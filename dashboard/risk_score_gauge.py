import streamlit as st
import plotly.graph_objects as go
import sqlite3

def risk_gauge(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT score
    FROM risk_scores
    ORDER BY timestamp DESC
    LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    score = row[0] if row else 0

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={'text': "System Risk Score"},
        gauge={'axis': {'range': [0, 100]}}
    ))

    st.plotly_chart(fig)