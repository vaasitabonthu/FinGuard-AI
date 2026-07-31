import streamlit as st
import pandas as pd

df = pd.read_csv("datasets/creditcard.csv")

st.title("📊 Dataset")

st.dataframe(df.head())

st.write(df.describe())

st.subheader("Fraud Distribution")

st.bar_chart(df["Class"].value_counts())

import matplotlib.pyplot as plt

fig,ax=plt.subplots(figsize=(12,8))

ax.imshow(df.corr())

st.pyplot(fig)