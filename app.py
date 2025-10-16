import cv2
import streamlit as st
import numpy as np
from PIL import Image

st.set_page_config(page_title="Pencil Sketch Converter", page_icon="🎨")

st.title("🎨 Image to Pencil Sketch Converter")
st.write("Upload an image and see it magically turn into a pencil sketch!")

# Upload Image
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Convert the file to an OpenCV image
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    # Convert to grayscale
    gray_img = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image
    inverted_gray = 255 - gray_img

    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(inverted_gray, (21, 21), 0)

    # Invert the blurred image
    inverted_blur = 255 - blurred

    # Create the pencil sketch
    sketch = cv2.divide(gray_img, inverted_blur, scale=256.0)

    # Convert to RGB for Streamlit display
    sketch_rgb = cv2.cvtColor(sketch, cv2.COLOR_GRAY2RGB)

    st.subheader("🖼️ Original Image")
    st.image(image, use_column_width=True)

    st.subheader("✏️ Pencil Sketch")
    st.image(sketch_rgb, use_column_width=True)

    # Save option
    result = Image.fromarray(sketch)
    st.download_button(
        label="📥 Download Sketch",
        data=cv2.imencode('.png', sketch)[1].tobytes(),
        file_name="pencil_sketch.png",
        mime="image/png"
    )
else:
    st.info("Please upload an image to get started.")
