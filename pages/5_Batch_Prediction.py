import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Batch Prediction",
    page_icon="📂",
    layout="wide"
)

st.title("📂 Batch Fraud Prediction")

st.write(
    "Upload a CSV file containing transaction data to detect fraudulent transactions."
)

# ------------------------
# Load Model
# ------------------------

@st.cache_resource
def load_model():
    return joblib.load("models/best_model.pkl")

model = load_model()

# ------------------------
# Upload CSV
# ------------------------

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Dataset")

    st.dataframe(df.head())

    # Remove Class column if available
    if "Class" in df.columns:
        X = df.drop("Class", axis=1)
    else:
        X = df.copy()

    predictions = model.predict(X)

    probabilities = model.predict_proba(X)

    df["Prediction"] = predictions

    df["Fraud Probability"] = probabilities[:,1]

    st.subheader("Prediction Results")

    st.dataframe(df)

    fraud_df = df[df["Prediction"] == 1]

    st.subheader("Detected Fraud Transactions")

    st.dataframe(fraud_df)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Transactions",
        len(df)
    )

    col2.metric(
        "Fraud Detected",
        len(fraud_df)
    )

    col3.metric(
        "Fraud %",
        f"{len(fraud_df)/len(df)*100:.2f}%"
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Results",
        csv,
        "Fraud_Prediction.csv",
        "text/csv"
    )