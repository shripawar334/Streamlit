import streamlit as st
import pandas as pd

st.set_page_config(page_title="📁 File Upload Demo", page_icon="📂")

st.title("📁 File Upload Example")

# Upload file
uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File Uploaded Successfully!")
    
    # Show Data Preview
    st.write("### 🧾 Data Preview:")
    st.dataframe(df.head())

    # Show file info
    st.write(f"**Rows:** {df.shape[0]} | **Columns:** {df.shape[1]}")
    
    # Show summary
    st.write("### 📊 Summary Statistics:")
    st.write(df.describe())
else:
    st.info("📎 Upload a CSV file to begin analysis.")
