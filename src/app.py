import streamlit as st
import pandas as pd

df = pd.read_csv("data/first_alarm_results.csv")

st.title("Industrial First Alarm Analytics")

st.dataframe(df)

st.subheader("Most Common First Alarms")

alarm_counts = df["alarm_tag"].value_counts()

st.bar_chart(alarm_counts)