from datetime import datetime
import json
import os
import sqlite3

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_FILE = os.path.join(BASE_DIR, "logs", "alerts.log")
DB_FILE = os.path.join(BASE_DIR, "database", "alerts_db.json")
DB_SQLITE = os.path.join(BASE_DIR, "database", "security_monitor.db")


def generate_alert(alert_type, device, severity):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    alert = {
        "alert_type": alert_type,
        "device": device,
        "severity": severity,
        "timestamp": timestamp
    }

    print("\nSECURITY ALERT:", alert)

    save_log(alert)
    save_database(alert)
    save_sqlite(alert)


def save_log(alert):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(alert) + "\n")


def save_database(alert):
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)

    try:
        with open(DB_FILE, "r") as db:
            alerts = json.load(db)
    except (FileNotFoundError, json.JSONDecodeError):
        alerts = []

    alerts.append(alert)

    with open(DB_FILE, "w") as db:
        json.dump(alerts, db, indent=4)

def save_sqlite(alert):

    conn = sqlite3.connect(DB_SQLITE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alerts (alert_type, device, severity, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        alert["alert_type"],
        alert["device"],
        alert["severity"],
        alert["timestamp"]
    ))

    conn.commit()
    conn.close()


# Test alert (for testing the module)
if __name__ == "__main__":
    generate_alert("Unauthorized Access", "Temperature_Sensor_01", "High")