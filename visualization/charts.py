import sqlite3
import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "database", "security_monitor.db")


def connect_db():
    return sqlite3.connect(DB_FILE)


def traffic_chart():

    conn = connect_db()

    query = """
    SELECT timestamp, COUNT(*) as messages
    FROM mqtt_messages
    GROUP BY timestamp
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    if df.empty:
        print("No traffic data available.")
        return

    plt.figure(figsize=(10,5))

    plt.plot(df["timestamp"], df["messages"], marker="o")

    plt.title("MQTT Traffic Over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("Messages")

    plt.xticks(rotation=45)

    output = os.path.join(BASE_DIR, "traffic_graph.png")

    plt.savefig(output)

    print("Traffic graph saved:", output)


def device_activity():

    conn = connect_db()

    query = """
    SELECT device, COUNT(*) as messages
    FROM mqtt_messages
    GROUP BY device
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    if df.empty:
        print("No device activity data.")
        return

    plt.figure(figsize=(8,5))

    plt.bar(df["device"], df["messages"])

    plt.title("Device Activity")
    plt.xlabel("Device")
    plt.ylabel("Messages")

    output = os.path.join(BASE_DIR, "device_activity.png")

    plt.savefig(output)

    print("Device activity graph saved:", output)


if __name__ == "__main__":

    traffic_chart()

    device_activity()