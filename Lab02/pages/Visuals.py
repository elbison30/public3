import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title="Data Visualizations",
    page_icon="📈",
)

st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # pages/ -> root
csv_path = os.path.join(BASE_DIR, "data.csv")
json_path = os.path.join(BASE_DIR, "data.json")

if os.path.exists(csv_path) and os.path.getsize(csv_path) > 0:
    csv_data = pd.read_csv(csv_path)
else:
    csv_data = pd.DataFrame(columns=["Category", "Value"])
    st.warning("CSV file is empty or missing.")

if os.path.exists(json_path) and os.path.getsize(json_path) > 0:
    with open(json_path, "r") as f:
        json_data = json.load(f)
else:
    json_data = {"chart_title": "", "data_points": []}
    st.warning("JSON file is empty or missing.")

st.divider()
st.header("Graphs")

st.subheader("Graph 1: Static Bar Chart (CSV)")
if not csv_data.empty:
    st.bar_chart(csv_data.set_index("Category")["Value"], color="#FF0000")
    st.caption("This static bar chart shows the values for each category submitted via the survey.")
else:
    st.warning("No CSV data available for Graph 1.")

# Graph 2: Dynamic Line Chart (CSV)
st.subheader("Graph 2: Dynamic Line Chart (CSV)")
categories = csv_data["Category"].unique() if not csv_data.empty else []

if "selected_category" not in st.session_state:
    st.session_state.selected_category = categories[0] if len(categories) > 0 else None

if len(categories) > 0:
    st.session_state.selected_category = st.selectbox(
        "Select a category to view its line chart:", 
        categories,
        index=list(categories).index(st.session_state.selected_category) if st.session_state.selected_category else 0
    )  
    filtered_data = csv_data[csv_data["Category"] == st.session_state.selected_category]
    st.line_chart(filtered_data.set_index("Category")["Value"])  
    st.caption(f"Line chart for the category: {st.session_state.selected_category}")
else:
    st.warning("No data available for the selected category.")

st.subheader(f"Graph 3: {json_data.get('chart_title', 'Dynamic JSON Chart')}")

if "data_points" in json_data and len(json_data["data_points"]) > 0:
    labels = [item["Category"] for item in json_data["data_points"]]

    if "selected_labels" not in st.session_state:
        st.session_state.selected_labels = labels

    st.session_state.selected_labels = st.multiselect(
        "Select items to display:",
        labels,
        default=st.session_state.selected_labels
    )

    filtered_json = {
        item["Category"]: item["value"]
        for item in json_data["data_points"]
        if item["Category"] in st.session_state.selected_labels
    }

    if filtered_json:
        st.bar_chart(
            pd.DataFrame.from_dict(filtered_json, orient="index", columns=["Value"])
        )
        st.caption(f"Bar chart showing selected items from **{json_data.get('chart_title', '')}**.")
    else:
        st.warning("No JSON items selected.")
else:
    st.warning("No valid data points found in JSON file.")
