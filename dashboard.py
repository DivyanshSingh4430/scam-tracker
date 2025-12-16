import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Scam Tracker Dashboard", layout="wide")

st.title("🛡️ Scam Metadata Monitoring Dashboard")
st.caption("Cybersecurity awareness & scam analysis tool")

conn = sqlite3.connect("scam_logs.db")
df = pd.read_sql("SELECT * FROM logs ORDER BY timestamp DESC", conn)

if df.empty:
    st.warning("No data collected yet.")
else:
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Clicks", len(df))
    col2.metric("Unique IPs", df['ip'].nunique())
    col3.metric("Countries", df['country'].nunique())

    st.subheader("📋 Raw Logs")
    st.dataframe(df, use_container_width=True)

    st.subheader("🌍 Country-wise Distribution")
    st.bar_chart(df['country'].value_counts())

    st.subheader("📱 Device Types")
    st.bar_chart(df['device'].value_counts())

    st.subheader("🌐 ISPs Involved")
    st.bar_chart(df['isp'].value_counts())