import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

def load_data():
    df= pd.read_csv("data/co2.csv")
    return df
df= load_data()

st.title("Data Overview")
st.write("In this section we will go over a rough overview of the data and what the rest of the dashboard contains")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Summary")
st.write(f"**Number of rows:** {df.shape[0]}")
st.write(f"**Number of columns:** {df.shape[1]}")
st.write(f"**Time range:** {df['year'].min()} - {df['year'].max()}")
st.write("**Missing values per column:**")
st.write(df.isnull().sum())