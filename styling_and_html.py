import streamlit as st

st.set_page_config(page_title="🎨 Styling & HTML Demo", page_icon="✨", layout="wide")

# --- HTML + Markdown Styling ---
st.markdown("""
<h1 style='text-align:center; color:#00BFFF;'>🎨 Streamlit Styling Demo</h1>
<p style='text-align:center; font-size:18px;'>Make your Streamlit app look <b>modern and beautiful</b> using custom HTML and CSS!</p>
<hr>
""", unsafe_allow_html=True)

# --- Colored Titles ---
st.markdown("<h3 style='color:#1E90FF;'>🌟 Section 1: Custom Colors</h3>", unsafe_allow_html=True)
st.success("✅ Success message — green color box")
st.warning("⚠️ Warning message — yellow color box")
st.error("❌ Error message — red color box")
st.info("💡 Info message — blue color box")

# --- Use custom container for highlight ---
st.markdown("""
<div style='background-color:#f0f8ff; padding:15px; border-radius:10px'>
<h4>💬 Tip:</h4>
<p>You can use <b>HTML tags</b> inside Streamlit Markdown by enabling <code>unsafe_allow_html=True</code>.</p>
</div>
""", unsafe_allow_html=True)

# --- Emojis and Icons with text ---
st.markdown("### ✨ Emojis Example")
st.write("🌧️ Rain, ☀️ Sun, 💨 Wind, 💻 Code, ❤️ Love, ⚙️ Settings")

# --- Custom horizontal line ---
st.markdown("<hr style='border:2px solid #4682B4;'>", unsafe_allow_html=True)

# --- Columns Layout Example ---
col1, col2 = st.columns(2)
with col1:
    st.markdown("<h4 style='color:#ff6347;'>Left Column 🍎</h4>", unsafe_allow_html=True)
    st.write("Add charts or data here.")
with col2:
    st.markdown("<h4 style='color:#32cd32;'>Right Column 🍏</h4>", unsafe_allow_html=True)
    st.write("Add predictions or text here.")

# --- Footer ---
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>🚀 Created by <b>Streamlit Learner</b> | Made with ❤️</p>", unsafe_allow_html=True)
