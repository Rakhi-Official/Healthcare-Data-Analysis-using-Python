import streamlit as st
import pandas as pd

df = pd.read_csv(r"C:\Users\rakhi\Desktop\tekchandsir\Healthcare\healthcare_dataset.csv")

st.title("Healthcare Analysis Dashboard")
st.metric("Total Patients", len(df))
st.metric("Average Billing", round(df["Billing Amount"].mean(), 2))
st.bar_chart(df["Medical Condition"].value_counts())
