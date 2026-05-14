import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("healthcare_data.csv")

st.title("Healthcare Data Dashboard")

st.subheader("Patient Data")
st.write(df)

st.sidebar.header("Filter Data")
hospital = st.sidebar.selectbox("Select Hospital", df["Hospital"].unique())

filtered_df = df[df["Hospital"] == hospital]

st.subheader("Disease Distribution")
fig1 = px.histogram(filtered_df, x="Disease", color="Disease")
st.plotly_chart(fig1)

st.subheader("Age Distribution")
fig2 = px.histogram(filtered_df, x="Age")
st.plotly_chart(fig2)

st.subheader("Billing by Disease")
fig3 = px.bar(filtered_df, x="Disease", y="Bill_Amount", color="Disease")
st.plotly_chart(fig3)

st.subheader("Gender Distribution")
fig4 = px.pie(filtered_df, names="Gender")
st.plotly_chart(fig4)
