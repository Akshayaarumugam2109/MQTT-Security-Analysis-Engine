import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TRAFFIC_DB = os.path.join(BASE_DIR, "database", "traffic_db.json")
ALERT_DB = os.path.join(BASE_DIR, "database", "alerts_db.json")

REPORT_FILE = os.path.join(BASE_DIR, "reports", "security_report.txt")


def generate_report():

    try:
        with open(TRAFFIC_DB) as f:
            traffic = json.load(f)
    except:
        traffic = []

    try:
        with open(ALERT_DB) as f:
            alerts = json.load(f)
    except:
        alerts = []

    devices = set()

    for t in traffic:
        devices.add(t["device_id"])

    report = f"""
MQTT SECURITY REPORT
--------------------

Total Messages : {len(traffic)}
Total Alerts   : {len(alerts)}
Active Devices : {len(devices)}

"""

    with open(REPORT_FILE, "w") as f:
        f.write(report)

    print("Report generated:", REPORT_FILE)


if __name__ == "__main__":
    generate_report()