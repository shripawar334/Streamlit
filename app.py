import streamlit as st

st.title("Hello Streamlit 👋")
st.header("My First Streamlit App ❤️")
st.write("Bhai, Streamlit chal gaya successfully!")

# Example input + output
name = st.text_input("Enter your name:")
laptop = st.selectbox("Select your laptop brand:", ["Dell", "HP", "Apple", "Lenovo", "Asus"])

if st.button("Submit"):
    st.success(f"Welcome, {name}! 🎉")
    st.success(f"You selected: {laptop}")
