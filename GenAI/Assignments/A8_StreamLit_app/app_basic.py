"""
Task 1: Basic Streamlit App (app_basic.py)

Create a basic Streamlit app that:

Displays a title: "Welcome to Streamlit!"
Shows a text input box for entering your name.
When user clicks a button "Greet Me", display: "Hello, ‹name›!"

Use:

st.title()
st.text_input()
st.button()
st.write()

"""

import streamlit as  st

st.title("Welcome to Streamlit!")

name = st.text_input("Enter your name:")
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")
