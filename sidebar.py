import streamlit as st

st.set_page_config(page_title="🧩 Sidebar & Layout", page_icon="🧱")

st.title("🧩 Streamlit Sidebar Demo")

# Sidebar components
st.sidebar.header("⚙️ Settings Panel")
name = st.sidebar.text_input("Enter your name:")
age = st.sidebar.number_input("Enter your age:", 1, 100)
color = st.sidebar.selectbox("Favorite Color:", ["Red", "Green", "Blue"])

# Main area
st.write("### 🎨 User Information")
st.write(f"👋 Hello **{name}**, Age: **{age}**, Favorite Color: **{color}**")

# Layout: two columns
st.subheader("📏 Two Column Layout")
col1, col2 = st.columns(2)

with col1:
    st.info("📘 This is the left column")
with col2:
    st.success("✅ This is the right column")

# Add expander
with st.expander("See Explanation"):
    st.write("The sidebar helps you keep the main area clean and interactive.")
