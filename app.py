
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Sales Forecast Dashboard")

df = pd.read_csv("train.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

monthly = df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum()

st.subheader("Monthly Sales Trend")

fig, ax = plt.subplots(figsize=(10,4))
ax.plot(monthly.index, monthly.values)
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
st.pyplot(fig)
