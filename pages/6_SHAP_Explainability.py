import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import streamlit as st

st.set_page_config(page_title="Explainable AI | FinGuard", page_icon="🔍", layout="wide")
st.title("Explainable AI")
st.caption("See which anonymised transaction features push the model towards fraud or genuine activity.")

@st.cache_data
def load_data():
    return pd.read_csv("datasets/creditcard.csv")

@st.cache_resource
def load_model():
    return joblib.load("models/best_model.pkl")

df = load_data()
model = load_model()
transaction_id = st.number_input("Transaction record", min_value=0, max_value=len(df) - 1, value=0)
transaction = df.iloc[int(transaction_id)]
X = transaction.drop("Class").to_frame().T
prediction = model.predict(X)[0]
probability = float(model.predict_proba(X)[0][1])

left, right = st.columns([1, 1.6])
with left:
    st.metric("Fraud probability", f"{probability:.2%}")
    (st.error if prediction == 1 else st.success)("Model recommends investigation" if prediction == 1 else "Model signal is low risk")
with right:
    st.caption("The chart below shows the contribution of each feature to the fraud-class probability. Positive values increase fraud risk.")

@st.cache_resource
def build_explainer():
    background = load_data().drop("Class", axis=1).sample(100, random_state=42)
    return shap.Explainer(load_model(), background), background

try:
    explainer, background = build_explainer()
    single_explanation = explainer(X)
    # The model returns shape (rows, features, classes). Waterfall requires
    # precisely one feature vector, so choose row 0 and class 1 (fraud).
    fraud_explanation = single_explanation[0, :, 1] if single_explanation.values.ndim == 3 else single_explanation[0]

    st.subheader("Why this transaction was scored this way")
    figure = plt.figure(figsize=(10, 6))
    shap.plots.waterfall(fraud_explanation, show=False)
    st.pyplot(figure, use_container_width=True)
    plt.close(figure)

    importance = pd.DataFrame({
        "Feature": X.columns,
        "Impact on fraud score": np.abs(fraud_explanation.values),
    }).sort_values("Impact on fraud score", ascending=False)
    st.subheader("Most influential features")
    st.dataframe(importance.head(10), hide_index=True, use_container_width=True)

    st.subheader("Overall feature behaviour")
    sample = background.copy()
    summary_explanation = explainer(sample)
    # Summary charts need (rows, features), therefore take fraud class only.
    summary_values = summary_explanation.values[:, :, 1] if summary_explanation.values.ndim == 3 else summary_explanation.values
    figure = plt.figure(figsize=(10, 6))
    shap.summary_plot(summary_values, sample, show=False)
    st.pyplot(figure, use_container_width=True)
    plt.close(figure)
except Exception as error:
    st.error("SHAP could not generate an explanation for this model.")
    with st.expander("Technical details"):
        st.exception(error)
