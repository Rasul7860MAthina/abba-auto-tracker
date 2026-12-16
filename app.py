
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Abba Auto Tracker", page_icon="🚕")

st.title("🚕 Abba Auto Income & Expense Tracker")
st.write("Daily Income, Expenses, Savings and Reports")

st.info("Database connection will be configured next.")

st.subheader("Daily Income Entry")

entry_date = st.date_input("Date", date.today())
income = st.number_input("Auto Income (₹)", min_value=0.0)
diesel = st.number_input("Diesel Expense (₹)", min_value=0.0)
personal = st.number_input("Personal Expense (₹)", min_value=0.0)

profit = income - diesel - personal

st.metric("Daily Profit", f"₹{profit:,.2f}")

st.subheader("Reports")
report_type = st.selectbox("Choose Report", ["Daily", "Monthly", "Yearly"])

if report_type == "Daily":
    period = st.date_input("Select Date", date.today())
elif report_type == "Monthly":
    period = st.text_input("Enter Month", date.today().strftime("%Y-%m"))
else:
    period = st.text_input("Enter Year", str(date.today().year))

st.warning("Permanent database setup is the next step.")
