import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
import os
from streamlit_autorefresh import st_autorefresh

# --------------------------
# AUTO REFRESH
# --------------------------

st_autorefresh(interval=4000)

# --------------------------
# DATABASE
# --------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE_DIR,"database","security_monitor.db")

conn = sqlite3.connect(DB)

st.set_page_config(layout="wide")

st.title("IoT Security Monitoring Dashboard")

# --------------------------
# METRICS
# --------------------------

devices = pd.read_sql_query(
"SELECT COUNT(DISTINCT device) devices FROM mqtt_messages",
conn)

messages = pd.read_sql_query(
"SELECT COUNT(*) messages FROM mqtt_messages",
conn)

attacks = pd.read_sql_query(
"SELECT COUNT(*) attacks FROM attacks",
conn)

risk = pd.read_sql_query(
"SELECT score FROM risk_scores ORDER BY timestamp DESC LIMIT 1",
conn)

risk_score = risk["score"][0] if not risk.empty else 0

c1,c2,c3,c4 = st.columns(4)

c1.metric("Active Devices",devices.devices[0])
c2.metric("Messages/sec",messages.messages[0])
c3.metric("Attacks",attacks.attacks[0])
c4.metric("Risk Score",risk_score)

st.divider()

# --------------------------
# DEVICE ACTIVITY
# --------------------------

col1,col2 = st.columns(2)

with col1:

    st.subheader("Device Activity")

    activity = pd.read_sql_query("""
    SELECT device,
    COUNT(*) messages
    FROM mqtt_messages
    GROUP BY device
    """,conn)

    fig = px.line(
        activity,
        x="device",
        y="messages",
        markers=True
    )

    st.plotly_chart(fig,use_container_width=True)

# --------------------------
# TRAFFIC ANALYSIS
# --------------------------

with col2:

    st.subheader("Traffic Analysis")

    traffic = pd.read_sql_query("""
    SELECT strftime('%H:%M:%S',timestamp) time,
    COUNT(*) total
    FROM mqtt_messages
    GROUP BY time
    """,conn)

    fig = px.line(
        traffic,
        x="time",
        y="total"
    )

    st.plotly_chart(fig,use_container_width=True)

st.divider()
st.subheader("Network Visualization")

data = pd.read_sql_query("""
SELECT device,topic
FROM mqtt_messages
""",conn)

if not data.empty:

    G = nx.Graph()

    for _,row in data.iterrows():
        G.add_edge(row["device"],row["topic"])

    pos = nx.spring_layout(G)

    edge_x=[]
    edge_y=[]

    for edge in G.edges():

        x0,y0 = pos[edge[0]]
        x1,y1 = pos[edge[1]]

        edge_x += [x0,x1,None]
        edge_y += [y0,y1,None]

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        line=dict(width=1,color='gray'),
        hoverinfo='none',
        mode='lines'
    )

    node_x=[]
    node_y=[]
    text=[]

    for node in G.nodes():

        x,y = pos[node]

        node_x.append(x)
        node_y.append(y)
        text.append(node)

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode='markers+text',
        text=text,
        textposition="bottom center",
        marker=dict(
            size=20,
            color='blue'
        )
    )

    fig = go.Figure(data=[edge_trace,node_trace])

    st.plotly_chart(fig,use_container_width=True)

st.divider()

# --------------------------
# LIVE ALERTS
# --------------------------

st.subheader("Live Alerts")

alerts = pd.read_sql_query("""
SELECT alert_type,device,severity,timestamp
FROM alerts
ORDER BY timestamp DESC
LIMIT 10
""",conn)

if alerts.empty:

    st.success("No alerts detected")

else:

    for _,row in alerts.iterrows():

        if row["severity"]=="HIGH":
            st.error(f"{row['alert_type']} detected on {row['device']}")

        elif row["severity"]=="MEDIUM":
            st.warning(f"{row['alert_type']} detected on {row['device']}")

        else:
            st.info(f"{row['alert_type']} detected")

st.divider()

# --------------------------
# SECURITY ANALYSIS OVERVIEW
# --------------------------

st.subheader("Security Analysis Overview")

analysis = pd.read_sql_query("""
SELECT alert_type,severity,timestamp
FROM alerts
ORDER BY timestamp DESC
LIMIT 10
""",conn)

st.dataframe(analysis)

conn.close()
st.dataframe(analysis)

conn.close()