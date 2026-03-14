import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_FILE = os.path.join(BASE_DIR, "logs", "mqtt_traffic.log")
DB_FILE = os.path.join(BASE_DIR, "database", "traffic_db.json")


def log_traffic(data):

    # Write to log file
    with open(LOG_FILE, "a") as log:
        log.write(str(data) + "\n")

    # Save to simple database
    try:
        with open(DB_FILE, "r") as db:
            existing = json.load(db)
    except:
        existing = []

    existing.append(data)

    with open(DB_FILE, "w") as db:
        json.dump(existing, db, indent=4)