"""
Task 2: Price Calculator (app_discount.py)

Build a simple price calculator app that:

Takes product price (number input)
Takes discount percentage (slider from 0 to 50%)
On button click, calculates discounted price
Shows result using st.success()

Example:

Original Price: 1000
Discount: 10%
Final Price: 900

Extra (optional): Show comparison in a small table: Before | After
(Use st.table() with a simple list of lists.)
"""

import streamlit as st

st.title("Price Calculator")

price = st.number_input("Enter price of the product", min_value=0.0, value=0.0, max_value=10000.0)
discount = st.slider("Select discount percentage", min_value=0.0, value=10.0, max_value=50.0)

if st.button("Calculate Discount"):
    discount_amount = price * (discount / 100)
    final_price = price - discount_amount
    st.success(f"Final price: {final_price:.2f} after discount of {discount}%")
    st.table([
            ["Before", "After"],
            [price, round(final_price, 2)]
        ])
