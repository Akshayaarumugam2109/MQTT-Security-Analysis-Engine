import streamlit as st
import sqlite3

from metric_cards import show_metrics
from alerts_panel import show_alerts
from device_activity_chart import device_activity
from risk_score_gauge import risk_gauge
from network_map import show_network
from security_overview_table import security_overview
from vulnerabilities_panel import vulnerabilities


def render_dashboard(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT device) FROM mqtt_messages")
    devices = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM mqtt_messages")
    messages = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attacks")
    attacks = cursor.fetchone()[0]

    cursor.execute("""
    SELECT score
    FROM risk_scores
    ORDER BY timestamp DESC
    LIMIT 1
    """)

    row = cursor.fetchone()

    risk = row[0] if row else 0

    conn.close()

    show_metrics(devices, messages, attacks, risk)

    device_activity(db)

    risk_gauge(db)

    show_network(db)

    show_alerts(db)

    security_overview(db)

    vulnerabilities(db)