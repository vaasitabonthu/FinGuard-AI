import joblib
import pandas as pd
import streamlit as st
st.set_page_config(page_title="Alert Triage | FinGuard",page_icon="Search",layout="wide")
@st.cache_data
def load_data(): return pd.read_csv("datasets/creditcard.csv")
@st.cache_resource
def load_model(): return joblib.load("models/best_model.pkl")
df=load_data();model=load_model();st.session_state.setdefault("case_log",[])
st.title("Alert triage");st.caption("Use model output to focus the review; record a human decision before closing a case.")
ids=df.index[df.Class.eq(1)].tolist();mode=st.radio("Choose a transaction",["Prioritised fraud alert","Any dataset record"],horizontal=True);tx_id=st.number_input("Transaction record",0,len(df)-1,ids[0] if mode.startswith("Prioritised") else 0);tx=df.iloc[int(tx_id)];X=tx.drop("Class").to_frame().T;p=float(model.predict_proba(X)[0][1]);risk="Critical" if p>=.85 else "High" if p>=.5 else "Medium" if p>=.2 else "Low"
a,b=st.columns([.8,1.6])
with a:
 st.subheader("Assessment");st.metric("Risk score",f"{p:.1%}",risk);st.progress(p);st.error("Model recommends investigation") if model.predict(X)[0] else st.success("Model signal is low risk");st.caption("Assistive recommendation — not an automatic decision.")
with b:
 st.subheader("Transaction context");x,y,z=st.columns(3);x.metric("Amount",f"${tx.Amount:,.2f}");y.metric("Dataset time",f"{tx.Time/3600:.1f} hours");z.metric("Known label","Fraud" if tx.Class else "Genuine");
 with st.expander("View anonymised feature data"): st.dataframe(X,hide_index=True,use_container_width=True)
st.divider();a,b=st.columns([1.25,1])
with a:
 st.subheader("Record your decision")
 with st.form("decision",clear_on_submit=True):
  d=st.selectbox("Disposition",["Escalate for investigation","Confirm fraud","Mark genuine","Request more information"]);checks=st.multiselect("Review checks completed",["Amount is unusual","Velocity or pattern concern","Customer contact required","Known merchant pattern","No concerning evidence found"]);note=st.text_area("Case note",placeholder="Brief rationale for the decision...");save=st.form_submit_button("Save case decision",type="primary")
 if save: st.session_state.case_log.append({"Record":int(tx_id),"Risk score":p,"Disposition":d,"Checks":", ".join(checks),"Note":note});st.success("Decision saved for this session.")
with b:
 st.subheader("Investigation checklist");st.markdown("- Compare amount and timing with expected activity.\n- Look for linked alerts before customer contact.\n- Keep a concise rationale for audit review.\n- Escalate high-exposure cases promptly.")
if st.session_state.case_log: st.subheader("Session decision log");st.dataframe(pd.DataFrame(st.session_state.case_log),hide_index=True,use_container_width=True)

