"""
Task 4: Mini Dashboard (app_dashboard.py)

Create a small dashboard with:

Title + Description — "Simple Sales Dashboard"
A selectbox with months:
months = ["January", "February", "March", "April"]
A static dictionary of monthly sales:
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}
Display selected month's sales using: st.metric() OR st.write()
Display a bar chart using: st.bar_chart(list(sales.values()))

(No pandas required — simple list is allowed.)
"""

import streamlit as st


st.title("Simple Sales Dashboard")
st.write("Description : This is a mini dashboard for quick monthly sales overview.")

months = ["January", "February", "March", "April"]

selected_month = st.selectbox("Select a month", months)

sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000
}

st.metric(label=f"Sales in {selected_month}", value=sales[selected_month])

st.write("*Monthly Sales Overview*")
st.bar_chart(list(sales.values()))
