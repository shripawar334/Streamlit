import streamlit as st

st.set_page_config(page_title="Streamlit Basics", page_icon="💻")

st.title("👋 Streamlit Basics Demo")
st.header("1️⃣ Display Text Elements")
st.subheader("This is a subheader example")
st.text("This is plain text.")
st.markdown("**Bold text** and *italic text* with markdown.")
st.write("👉 st.write() can show numbers, DataFrames, and even charts!")

if st.button("Click Me"):
    st.success("You clicked the button 🎉")
