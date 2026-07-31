import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="FinGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.stApp{
    background-color:#f7f9fc;
    color:#172033;
}

/* Keep text readable when a dark browser theme is active. */
[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4,
[data-testid="stAppViewContainer"] h5,
[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] li,
[data-testid="stAppViewContainer"] label,
[data-testid="stAppViewContainer"] .stMarkdown{
    color:#172033;
}

/* Navigation uses a dark background, so it needs its own light text palette. */
[data-testid="stSidebar"],
[data-testid="stSidebar"] a,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label{
    color:#e8f0ff !important;
}

[data-testid="stSidebar"] a:hover{
    color:#ffffff !important;
    background-color:rgba(255,255,255,0.12);
    border-radius:6px;
}

[data-testid="stSidebar"] input{
    color:#172033 !important;
    background-color:#ffffff !important;
}
.hero{
    background:linear-gradient(135deg,#10233f,#1d4f78);
    padding:50px;
    border-radius:20px;
    color:white;
    margin-bottom:25px;
}

.hero h1{
    font-size:52px;
    margin-bottom:10px;
    color:white;
}

.hero h5{
    color:white;
}
.hero p{
    font-size:20px;
    color:#dbeafe;
}

.feature-box{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.08);
    margin-bottom:15px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Hero Section
# -----------------------------
st.markdown("""
<div class="hero">

<h5>🛡️ FRAUD OPERATIONS WORKSPACE</h5>

<h1>FinGuard AI</h1>

<p>
AI-Powered Financial Fraud Detection & Risk Analytics Platform
</p>

</div>
""", unsafe_allow_html=True)

# -----------------------------
# Main Layout
# -----------------------------
col1, col2 = st.columns([2,1])

with col1:

    st.subheader("📋 Analyst Workflow")

    st.markdown("""
### This application provides:

- 📊 Dashboard
- 📈 Data Analysis
- 🤖 Model Comparison
- 💳 Fraud Prediction
- 📂 Batch Prediction
- 🔍 Explainable AI (SHAP)
- ℹ️ About Project
""")

    st.success("👈 Use the left sidebar to navigate between all pages.")

with col2:

    st.info("""
### About FinGuard AI

This platform uses Machine Learning models to detect fraudulent
credit card transactions and explain predictions using SHAP
Explainable AI.

It helps analysts identify fraud with confidence.
""")

# -----------------------------
# Features
# -----------------------------
st.divider()

st.subheader("⭐ Key Features")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
<div class="feature-box">

### 📊 Dashboard

View fraud statistics, KPIs and insights.

</div>
""", unsafe_allow_html=True)

with c2:
    st.markdown("""
<div class="feature-box">

### 💳 Fraud Detection

Predict whether a transaction is Genuine or Fraudulent.

</div>
""", unsafe_allow_html=True)

with c3:
    st.markdown("""
<div class="feature-box">

### 🔍 Explainable AI

Understand why the model predicted fraud using SHAP.

</div>
""", unsafe_allow_html=True)

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Developed using Python • Streamlit • Scikit-learn • XGBoost • LightGBM • SHAP"
)


