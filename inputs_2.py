import streamlit as st

st.title("🧮 Input Widgets Demo")

name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", 1, 100)
rating = st.slider("Rate this app", 1, 10, 5)
date = st.date_input("Select a date")

if st.button("Submit"):
    st.write(f"👋 Hello **{name}**, Age: {age}, Rating: {rating}/10, Date: {date}")
