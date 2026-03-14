import sqlite3
import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "database", "security_monitor.db")


def connect_db():
    return sqlite3.connect(DB_FILE)


def topic_heatmap():

    conn = connect_db()

    query = """
    SELECT topic, COUNT(*) as count
    FROM mqtt_messages
    GROUP BY topic
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    if df.empty:
        print("No topic data available.")
        return

    plt.figure(figsize=(8,5))

    sns.heatmap(df[["count"]], annot=True, yticklabels=df["topic"])

    plt.title("MQTT Topic Activity Heatmap")

    output = os.path.join(BASE_DIR, "topic_heatmap.png")

    plt.savefig(output)

    print("Topic heatmap saved:", output)


if __name__ == "__main__":
    topic_heatmap()