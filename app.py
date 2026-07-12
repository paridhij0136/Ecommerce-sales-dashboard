import streamlit as st
import pandas as pd



# Read dataset
df = pd.read_csv("SampleSuperstore.csv", encoding="latin1")



st.sidebar.header("Filters")
metrics = st.sidebar.selectbox(
    "Select Metric",
    ["Sales", "Profit", "Quantity"]
)

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df["Category"].unique())
)

# Apply Filter
if category != "All":
    filtered_df = df[df["Category"] == category]
else:
    filtered_df = df    







# Title
st.title("E-Commerce Sales Dashboard")

# Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Sales", f"₹ {filtered_df['Sales'].sum():,.2f}")

with col2:
    st.metric("Total Profit", f"₹ {filtered_df['Profit'].sum():,.2f}")

with col3:
    st.metric("Total Orders", len(filtered_df))






import matplotlib.pyplot as plt

category_sales = df.groupby("Category")[metrics].sum()
fig, ax = plt.subplots()
category_sales.plot(kind="bar", ax=ax)

st.header("Top 10 Products by " + metrics)
top_products = (
    filtered_df.groupby("Product Name")[metrics]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
fig, ax = plt.subplots(figsize=(10,5))

top_products.plot(kind="barh", ax=ax)

st.pyplot(fig)





st.dataframe(df)        