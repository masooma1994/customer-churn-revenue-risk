import pandas as pd
import streamlit as st

st.title("Customer Churn and Revenue at Risk")
st.caption("Scored as of 11 September 2011. Data: UCI Online Retail II (CC BY 4.0).")

df = pd.read_csv("scores.csv")
min_prob = st.slider("Minimum churn probability", 0.0, 1.0, 0.5, 0.05)
min_spend = st.number_input("Minimum past spend (£)", value=1000, step=500)

view = df[(df["churn_prob"] >= min_prob) & (df["past_spend"] >= min_spend)]
st.metric("Customers to contact", len(view))
st.metric("Risk-weighted past spend", f"£{view['at_risk'].sum():,.0f}")
st.dataframe(view)
