import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fraud-Ops Dashboard", layout="wide")
st.title("🛡️ Fraud-Ops Alert Dashboard")
st.markdown("Live view of transactions flagged for manual review.")

mock_db_data = pd.DataFrame({
    'Transaction_ID': ['TXN-9021', 'TXN-9022', 'TXN-9023'],
    'Time': ['10:42 AM', '10:45 AM', '11:02 AM'],
    'Amount': ['$1,250.00', '$45.00', '$3,400.00'],
    'Risk_Score': ['98%', '82%', '91%'],
    'Status': ['Pending Review', 'Pending Review', 'Pending Review']
})

col1, col2, col3 = st.columns(3)
col1.metric("New Alerts Today", "3")
col2.metric("Value at Risk", "$4,695.00")
col3.metric("Database Status", "Neon DB Connected")

st.subheader("High Priority Alerts")
st.dataframe(mock_db_data, use_container_width=True)
