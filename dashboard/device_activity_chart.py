import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

def device_activity(db):

    conn = sqlite3.connect(db)

    query = """
    SELECT device, COUNT(*) as messages
    FROM mqtt_messages
    GROUP BY device
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    fig = px.bar(
        df,
        x="device",
        y="messages",
        title="Device Activity"
    )

    st.plotly_chart(fig, use_container_width=True)