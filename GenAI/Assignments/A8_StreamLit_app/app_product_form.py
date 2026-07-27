"""
Task 3: Product Form (app_product_form.py)

Create a simple form UI:

Use Streamlit sidebar to enter:
Product Name
Category (selectbox with 3–5 options)
Price
When user clicks "Add Product", show:
A success message
The product details in a clean format

Use components:

st.sidebar.text_input
st.sidebar.selectbox
st.sidebar.number_input
st.sidebar.button
"""

import streamlit as st

st.title("Product Form app")

st.sidebar.header("Enter Product Details")

product_name = st.sidebar.text_input("Product Name")

category = st.sidebar.selectbox(
    "Category",
    ["Electronics", "Clothing", "Groceries"]
)

price = st.sidebar.number_input("Price", min_value=0.0, step=10.0, value=10.0)

add_clicked = st.sidebar.button("Add Product")

if add_clicked:
    if product_name:
        st.success(f"Product {product_name} added successfully!")

        st.write("### Product Details")
        st.write(f"**Name:** {product_name}")
        st.write(f"**Price:** {price}")
        st.write(f"**Category:** {category}")
    else :
        st.error("Please Enter a product name before adding")
