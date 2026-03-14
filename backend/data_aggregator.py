import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "database", "security_monitor.db")


def connect_db():
    return sqlite3.connect(DB_FILE)


def get_device_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT device) FROM mqtt_messages")

    result = cursor.fetchone()[0]

    conn.close()

    return result


def get_message_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM mqtt_messages")

    result = cursor.fetchone()[0]

    conn.close()

    return result


def get_alerts():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT alert_type, device, severity, timestamp
    FROM alerts
    ORDER BY timestamp DESC
    LIMIT 10
    """)

    rows = cursor.fetchall()

    conn.close()

    alerts = []

    for row in rows:
        alerts.append({
            "type": row[0],
            "device": row[1],
            "severity": row[2],
            "timestamp": row[3]
        })

    return alerts


def get_attack_count():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM attacks")

    result = cursor.fetchone()[0]

    conn.close()

    return result


def get_risk_score():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT score FROM risk_scores
    ORDER BY timestamp DESC
    LIMIT 1
    """)

    row = cursor.fetchone()

    conn.close()

    if row:
        return row[0]
    else:
        return 0