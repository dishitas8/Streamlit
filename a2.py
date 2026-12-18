
import streamlit as st
import pandas as pd

st.title("App")

# Read CSV file
df = pd.read_csv("C:\\Users\\hp\\Desktop\\Sem 3\\dsaii\\50_Startups.csv")

# Display dataset
st.subheader("Dataset")
st.dataframe(df)

# Shape
st.subheader("Shape")
st.write(df.shape)

# First 5 rows
st.subheader("First 5 Rows")
st.write(df.head())

# Last 5 rows
st.subheader("Last 5 Rows")
st.write(df.tail())

# Statistical Description
st.subheader("Statistical Description")
st.write(df.describe())

# Null Values
st.subheader("Null Values")
st.write(df.isnull().sum())
