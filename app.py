import streamlit as st
import pandas as pd

# -----------------------------------
# Load Data
# -----------------------------------

df = pd.read_csv("data/first_alarm_results.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Create shift column from timestamp
def get_shift(hour):
    if 6 <= hour < 14:
        return "Day Shift"
    elif 14 <= hour < 22:
        return "Late Shift"
    else:
        return "Night Shift"

df["shift"] = df["timestamp"].dt.hour.apply(get_shift)

# -----------------------------------
# Dashboard Title
# -----------------------------------

st.title("Industrial First Alarm Analytics")

# -----------------------------------
# Filters
# -----------------------------------

machines = ["All"] + sorted(df["machine"].unique())
selected_machine = st.selectbox("Select Machine", machines)

shifts = ["All"] + sorted(df["shift"].unique())
selected_shift = st.selectbox("Select Shift", shifts)

min_date = df["timestamp"].min().date()
max_date = df["timestamp"].max().date()

date_range = st.date_input("Select Date Range", [min_date, max_date])

# -----------------------------------
# Apply Filters
# -----------------------------------

filtered_df = df.copy()

if selected_machine != "All":
    filtered_df = filtered_df[filtered_df["machine"] == selected_machine]

if selected_shift != "All":
    filtered_df = filtered_df[filtered_df["shift"] == selected_shift]

if len(date_range) == 2:
    start_date, end_date = date_range
    filtered_df = filtered_df[
        (filtered_df["timestamp"].dt.date >= start_date)
        &
        (filtered_df["timestamp"].dt.date <= end_date)
    ]

# -----------------------------------
# KPIs
# -----------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Machine Stops", len(filtered_df))

with col2:
    st.metric("Unique First Alarms", filtered_df["alarm_tag"].nunique())

with col3:
    most_common_alarm = (
        filtered_df["alarm_tag"].mode()[0]
        if not filtered_df.empty
        else "N/A"
    )
    st.metric("Most Common First Alarm", most_common_alarm)

# -----------------------------------
# Data Table
# -----------------------------------

st.subheader("Filtered Machine Stop Events")
st.dataframe(filtered_df)

# -----------------------------------
# Most Common First Alarms
# -----------------------------------

st.subheader("Most Common First Alarms")
alarm_counts = filtered_df["alarm_tag"].value_counts()
st.bar_chart(alarm_counts)

# -----------------------------------
# Alarm Pareto
# -----------------------------------

st.subheader("Alarm Pareto")

pareto_df = (
    filtered_df["alarm_tag"]
    .value_counts()
    .reset_index()
)

pareto_df.columns = ["alarm_tag", "count"]

pareto_df["percent"] = (
    pareto_df["count"] / pareto_df["count"].sum() * 100
).round(2)

st.dataframe(pareto_df)

# -----------------------------------
# Stops By Machine
# -----------------------------------

st.subheader("Stops By Machine")
machine_counts = filtered_df["machine"].value_counts()
st.bar_chart(machine_counts)

# -----------------------------------
# Stops By Shift
# -----------------------------------

st.subheader("Stops By Shift")
shift_counts = filtered_df["shift"].value_counts()
st.bar_chart(shift_counts)

# -----------------------------------
# Stops By Day
# -----------------------------------

st.subheader("Stops By Day")

stops_by_day = (
    filtered_df
    .set_index("timestamp")
    .resample("D")
    .size()
)

st.line_chart(stops_by_day)