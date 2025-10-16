import streamlit as st

# Set page config
st.set_page_config(page_title="Device Compatibility", page_icon="📱", layout="centered")

# Add a simple title and message
st.markdown(
    """
    <div style='text-align: center; margin-top: 100px;'>
        <h1 style='font-size: 40px; color: #FF4B4B;'>⚠️ Device Compatibility Notice</h1>
        <p style='font-size: 24px; color: #333;'>You need <b>iOS 26</b> or <b>Android 16</b> to run this site.</p>
    </div>
    """,
    unsafe_allow_html=True
)
