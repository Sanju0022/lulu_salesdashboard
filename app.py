import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Lulu Dashboard", layout="wide")

st.title("Lulu Hypermarket Sales Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("lulu_synthetic_data.csv")

df = load_data()

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.sidebar.header("Filters")
category = st.sidebar.multiselect("Product Category", df["Product_Category"].unique(), default=df["Product_Category"].unique())
segment = st.sidebar.multiselect("Customer Segment", df["Customer_Segment"].unique(), default=df["Customer_Segment"].unique())

filtered_df = df[(df["Product_Category"].isin(category)) & (df["Customer_Segment"].isin(segment))]

st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
col2.metric("Avg Rating", f"{filtered_df['Customer_Rating'].mean():.2f}")
col3.metric("Avg Discount", f"{filtered_df['Discount (%)'].mean():.2f}%")

st.subheader("Distribution (Bell Curve)")
numeric_cols = ["Price", "Quantity", "Discount (%)", "Sales", "Customer_Rating", "Store_Visits_Per_Month"]

for col in numeric_cols:
    fig, ax = plt.subplots()
    ax.hist(filtered_df[col], bins=30)
    ax.set_title(f"Distribution of {col}")
    st.pyplot(fig)

st.subheader("Sales by Category")
cat_sales = filtered_df.groupby("Product_Category")["Sales"].sum()
st.bar_chart(cat_sales)
