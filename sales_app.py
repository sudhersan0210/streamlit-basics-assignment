import streamlit as st #df is your dataframe
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 
# Task 1 - Build the App
st.title("Sales Dashboard")
st.subheader("A simple dashboard to visualize sales data")# Displays a title and a short subheader describing the app
df = pd.DataFrame({"Product" : ["Product A","Product B","Product C","Product D","Product E"], "Category" : ["Machine","Electronics", "Hardware","PVC", "Plastic"], "Sales" :["100","200","300","400","500"]})

selected_category = st.sidebar.selectbox("Select Category", options=df["Category"].unique())
filtered_df=df[df["Category"] == selected_category]
#show table
st.dataframe(filtered_df)
# Task 2 — Add a Sidebar
filtered_df["sales"]=filtered_df["Sales"].astype(int)
st.line_chart(filtered_df["sales"])
