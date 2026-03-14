import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_FILE = os.path.join(BASE_DIR, "security_monitor.db")


def connect_db():
    return sqlite3.connect(DB_FILE)


def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    # Devices table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS devices(
        device_id TEXT PRIMARY KEY,
        first_seen TEXT,
        last_seen TEXT,
        message_count INTEGER
    )
    """)

    # MQTT messages table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mqtt_messages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        device TEXT,
        payload TEXT,
        timestamp TEXT
    )
    """)

    # Alerts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alert_type TEXT,
        device TEXT,
        severity TEXT,
        timestamp TEXT
    )
    """)

    # Attacks table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attacks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        attack_type TEXT,
        device TEXT,
        timestamp TEXT
    )
    """)

    # Risk score table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS risk_scores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        score INTEGER,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

    print("Database tables created successfully")


def insert_message(topic, device, payload):

    conn = connect_db()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO mqtt_messages(topic, device, payload, timestamp)
    VALUES(?,?,?,?)
    """, (topic, device, payload, timestamp))

    conn.commit()
    conn.close()


def insert_alert(alert_type, device, severity):

    conn = connect_db()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO alerts(alert_type, device, severity, timestamp)
    VALUES(?,?,?,?)
    """, (alert_type, device, severity, timestamp))

    conn.commit()
    conn.close()


def insert_attack(attack_type, device):

    conn = connect_db()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO attacks(attack_type, device, timestamp)
    VALUES(?,?,?)
    """, (attack_type, device, timestamp))

    conn.commit()
    conn.close()


def insert_risk_score(score):

    conn = connect_db()
    cursor = conn.cursor()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO risk_scores(score, timestamp)
    VALUES(?,?)
    """, (score, timestamp))

    conn.commit()
    conn.close()