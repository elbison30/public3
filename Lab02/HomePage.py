import streamlit as st
import os

st.set_page_config(
    page_title="Homepage",
    page_icon="🏠",
)

st.title("Welcome to the Data Dashboard! 📊")

st.write("""
This application is designed to collect and visualize data.
You can navigate to the different pages using the sidebar on the left.

### How to use this app:
- **Survey Page**: Input new data into our CSV file.
- **Visuals Page**: View the data visualized in different graphs.

This project is part of CS 1301's Lab 2.
""")
