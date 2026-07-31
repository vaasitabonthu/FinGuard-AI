import streamlit as st

st.set_page_config(
    page_title="About FinGuard AI",
    page_icon="ℹ️",
    layout="wide"
)

st.title("🏦 About FinGuard AI")

st.markdown("""
## AI-Powered Financial Fraud Detection & Risk Analytics Platform

FinGuard AI is an intelligent fraud detection system that leverages Machine Learning
and Explainable AI to identify suspicious financial transactions.

The platform is designed to assist financial institutions in detecting fraudulent
activities with high accuracy while providing transparent explanations for every
prediction.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("🎯 Project Objectives")

    st.markdown("""
- Detect fraudulent credit card transactions
- Reduce financial losses
- Compare multiple ML models
- Explain AI predictions using SHAP
- Perform batch fraud analysis
- Provide an interactive analytics dashboard
""")

with col2:
    st.subheader("📂 Dataset")

    st.markdown("""
**Dataset Name**

Credit Card Fraud Detection Dataset

**Source**

Kaggle

**Records**

284,807 Transactions

**Fraud Cases**

492

**Features**

30 Features + Target Class
""")

st.divider()

st.subheader("🤖 Machine Learning Models")

st.table({
    "Model":[
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "XGBoost",
        "LightGBM"
    ]
})

st.divider()

st.subheader("🛠 Technology Stack")

tech1, tech2, tech3 = st.columns(3)

with tech1:
    st.markdown("""
### Backend

- Python
- Scikit-learn
- XGBoost
- LightGBM
""")

with tech2:
    st.markdown("""
### Frontend

- Streamlit
- Plotly
- Matplotlib
""")

with tech3:
    st.markdown("""
### Explainability

- SHAP
- Pandas
- NumPy
""")

st.divider()

st.subheader("⭐ Key Features")

st.markdown("""
- Interactive Dashboard
- Data Analysis
- Multiple ML Models
- Fraud Prediction
- Batch Prediction
- Explainable AI
- Download Prediction Reports
""")

st.divider()

st.subheader("📈 Future Enhancements")

st.markdown("""
- Real-time API Integration
- Live Fraud Monitoring
- Email Alerts
- User Authentication
- Cloud Deployment
- Deep Learning Models
- Anomaly Detection
""")

st.divider()

st.success("Developed as an AI & Machine Learning portfolio project using Python, Streamlit, and Explainable AI.")