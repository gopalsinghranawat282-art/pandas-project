
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="IPL Batsman Dashboard",
    layout="wide"
)

# Dashboard title
st.title("🏏 IPL Batsman Analysis Dashboard")
st.write("Analyze IPL batsmen and their total runs.")

# Load dataset
df = pd.read_csv("batsman_runs_ipl.csv")

# Calculate metrics
total_batsmen = df["batter"].nunique()
total_runs = df["batsman_run"].sum()
top_scorer = df.loc[df["batsman_run"].idxmax(), "batter"]
highest_runs = df["batsman_run"].max()

# Display metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Batsmen", total_batsmen)
col2.metric("Total Runs", total_runs)
col3.metric("Highest Run Scorer", top_scorer, f"{highest_runs} Runs")

# Batsman Search
st.subheader("🔎 Search Batsman")
search_name = st.text_input("Enter Batsman Name")

if search_name:
    result = df[
        df["batter"].str.contains(search_name, case=False, na=False)
    ]
    st.dataframe(result)

# Top 10 batsmen
st.subheader("🏆 Top 10 Run Scorers")
top_10 = df.nlargest(10, "batsman_run")

st.bar_chart(
    top_10,
    x="batter",
    y="batsman_run"
)

# Complete dataset
st.subheader("Batsman Dataset")
st.dataframe(df)
