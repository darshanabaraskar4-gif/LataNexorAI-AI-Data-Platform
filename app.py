import streamlit as st
import pandas as pd

st.title("LataNexorAI - AI Data Platform")
st.write("Konihi CSV taka, AI apoaap Clean karun Dashboard deil")

file = st.file_uploader("CSV File Taka", type=["csv"])
if file:
    df = pd.read_csv(file)
    st.write("Original Data:", df.head())
    st.write("Rows:", len(df))
    df = df.drop_duplicates()
    df = df.dropna()
    st.success(f"Cleaning Zala! Aata Rows: {len(df)}")
    st.write("Clean Data:", df.head())
    st.bar_chart(df.select_dtypes(include='number'))
    st.balloons()