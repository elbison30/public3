import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

st.title("Data Collection Survey 📝")
st.write("Please fill out the form below to add your data to the dataset.")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # pages/ -> root
csv_path = os.path.join(BASE_DIR, "data.csv")

with st.form("survey_form"):
    category_input = st.text_input("Enter a category:")
    value_input = st.text_input("Enter a corresponding value:")
    submitted = st.form_submit_button("Submit Data")

    if submitted:
        if category_input and value_input:
            new_row = pd.DataFrame({"Category": [category_input], "Value": [value_input]})

            if os.path.exists(csv_path):
                new_row.to_csv(csv_path, mode="a", index=False, header=False)
            else:
                new_row.to_csv(csv_path, index=False)
            
            st.success("Your data has been submitted!")
            st.write(f"You entered: **Category:** {category_input}, **Value:** {value_input}")
        else:
            st.error("Please enter both a category and a value.")

st.divider()
st.header("Current Data in CSV")

if os.path.exists(csv_path) and os.path.getsize(csv_path) > 0:
    current_data_df = pd.read_csv(csv_path)
    st.dataframe(current_data_df)
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")
