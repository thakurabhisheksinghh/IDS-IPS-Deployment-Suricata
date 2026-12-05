import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="SOC Monitoring Dashboard",
    page_icon="🛡️",
    layout="wide"
)

CSV_FILE = os.path.expanduser("~/suricata_alerts.csv")

st.title("🛡️ SOC Monitoring Dashboard")
st.caption("Suricata IDS | Security Alert Monitoring")

if not os.path.exists(CSV_FILE):
    st.error("CSV alert report not found.")
    st.stop()

df = pd.read_csv(CSV_FILE)

total_alerts = len(df)
high = len(df[df["severity"] == 1])
medium = len(df[df["severity"] == 2])
low = len(df[df["severity"] == 3])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", total_alerts)
col2.metric("High Severity", high)
col3.metric("Medium Severity", medium)
col4.metric("Low Severity", low)

st.divider()

st.subheader("Alert Summary")

if not df.empty:
    st.bar_chart(df["signature"].value_counts())

st.subheader("Detected Security Events")

st.dataframe(df, use_container_width=True)

st.subheader("Source IP Analysis")

st.write(df["source_ip"].value_counts())

st.success("Dashboard loaded successfully!")
