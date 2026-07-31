import pandas as pd
import plotly.express as px
import streamlit as st
st.set_page_config(page_title="Command Centre | FinGuard",page_icon="Shield",layout="wide")
@st.cache_data
def load_data(): return pd.read_csv("datasets/creditcard.csv")
df=load_data(); fraud=df[df.Class.eq(1)].copy(); fraud["hour"]=(fraud.Time/3600).astype(int)
queue=fraud.nlargest(12,"Amount")[["Amount","Time"]].copy(); queue.insert(0,"Alert ID",[f"ALT-{1001+i}" for i in range(len(queue))]); queue["Priority"]=["Critical"]*4+["High"]*5+["Medium"]*3; queue["Status"]=["New","In review","Escalated"]*4
st.title("Command centre");st.caption("Operational overview | sample data snapshot")
c1,c2,c3,c4=st.columns(4);c1.metric("Open alerts",len(queue),"3 since last review");c2.metric("Critical priority",4,"Needs immediate attention");c3.metric("Potential exposure",f"${queue.Amount.sum():,.0f}");c4.metric("Confirmed fraud",f"{len(fraud):,}",f"{len(fraud)/len(df):.2%} of transactions")
st.warning("Priority action: review critical alerts before they age out of the response window.")
a,b=st.columns([1.45,1])
with a:
 st.subheader("Priority queue");st.dataframe(queue,hide_index=True,use_container_width=True,column_config={"Amount":st.column_config.NumberColumn(format="$%.2f")});st.page_link("pages/4_Fraud_Prediction.py",label="Investigate an alert",icon="➡️")
with b:
 st.subheader("When fraud occurred");h=fraud.groupby("hour").size().reset_index(name="confirmed fraud");fig=px.bar(h,x="hour",y="confirmed fraud",color_discrete_sequence=["#e05263"]);fig.update_layout(height=290,margin=dict(l=0,r=0,t=20,b=0));st.plotly_chart(fig,use_container_width=True)
st.subheader("Team pulse");x,y,z=st.columns(3);x.info("**Queue health**\n12 open · 4 unassigned");y.success("**Decisions today**\n8 closed · 75% within SLA");z.warning("**Watchlist**\n3 linked alerts need a pattern review")

