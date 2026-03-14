import streamlit as st

def show_metrics(devices, messages, attacks, risk):

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Active Devices", devices)
    col2.metric("Messages", messages)
    col3.metric("Attacks", attacks)
    col4.metric("Risk Score", risk)