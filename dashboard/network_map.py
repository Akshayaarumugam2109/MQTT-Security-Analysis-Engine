import streamlit as st
import sqlite3
import networkx as nx
import matplotlib.pyplot as plt

def show_network(db):

    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("SELECT device, topic FROM mqtt_messages")
    rows = cursor.fetchall()

    conn.close()

    G = nx.Graph()

    for device, topic in rows:
        G.add_edge(device, topic)

    # Smaller figure size
    fig = plt.figure(figsize=(4,4))

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="#4F9CF9",
        node_size=1200,
        font_size=8,
        edge_color="gray"
    )

    st.pyplot(fig)