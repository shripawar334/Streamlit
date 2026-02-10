import streamlit as st
import pandas as pd

st.title("📊 Display Data")

df = pd.DataFrame({
    "Name": ["Shripad", "Manas", "Ravi"],
    "Score": [85, 92, 78]
})

st.dataframe(df)
st.table(df)

st.bar_chart(df["Score"])
st.line_chart(df["Score"])
