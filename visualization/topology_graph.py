import sqlite3
import os
import networkx as nx
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, "database", "security_monitor.db")


def connect_db():
    return sqlite3.connect(DB_FILE)


def generate_topology():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT device, topic FROM mqtt_messages")

    rows = cursor.fetchall()

    conn.close()

    if not rows:
        print("No topology data.")
        return

    G = nx.Graph()

    for device, topic in rows:
        G.add_edge(device, topic)

    plt.figure(figsize=(8,8))

    pos = nx.spring_layout(G)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2000
    )

    output = os.path.join(BASE_DIR, "network_topology.png")

    plt.savefig(output)

    print("Network topology saved:", output)


if __name__ == "__main__":
    generate_topology()