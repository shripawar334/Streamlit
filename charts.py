import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="📈 Charts Demo", page_icon="📊")

st.title("📊 Streamlit Charts Demo")

# Create sample data
data = pd.DataFrame({
    'Year': [2019, 2020, 2021, 2022, 2023],
    'Sales': [120, 200, 150, 300, 250],
    'Profit': [40, 70, 50, 100, 90]
})

# --- Streamlit built-in charts ---
st.subheader("1️⃣ Built-in Streamlit Charts")
st.line_chart(data[['Sales', 'Profit']])
st.bar_chart(data[['Sales', 'Profit']])
st.area_chart(data[['Sales', 'Profit']])

# --- Matplotlib chart example ---
st.subheader("2️⃣ Matplotlib Chart")
fig, ax = plt.subplots()
ax.plot(data['Year'], data['Sales'], marker='o', label='Sales')
ax.plot(data['Year'], data['Profit'], marker='s', label='Profit')
ax.set_title("Sales vs Profit")
ax.legend()
st.pyplot(fig)

# --- Random data visualization ---
st.subheader("3️⃣ Random Data Chart")
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['A', 'B', 'C'])
st.line_chart(chart_data)
