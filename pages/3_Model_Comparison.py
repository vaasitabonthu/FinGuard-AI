import streamlit as st
import pandas as pd

comparison=pd.read_csv("models/model_comparison.csv")

st.title("🤖 Model Comparison")

st.dataframe(comparison)

st.bar_chart(
    comparison.set_index("Model")["F1 Score"]
)