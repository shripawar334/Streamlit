import streamlit as st

st.set_page_config(page_title="🎬 Media Demo", page_icon="📸")

st.title("🎥 Streamlit Media Elements")

# --- Image display ---
st.subheader("🖼️ Image Display")
st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/15/Clouds_over_the_Atlantic_Ocean.jpg/800px-Clouds_over_the_Atlantic_Ocean.jpg",
         caption="Beautiful Sky 🌦️", use_container_width=True)

# --- Audio playback ---
st.subheader("🎵 Audio Playback")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")

# --- Video playback ---
st.subheader("🎞️ Video Playback")
st.video("https://www.w3schools.com/html/mov_bbb.mp4")

# --- Expander example ---
with st.expander("💡 Tip"):
    st.write("You can load media files locally or from a URL!")
