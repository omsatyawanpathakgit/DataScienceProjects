
import streamlit as st
import numpy as np
import cv2
import joblib
from PIL import Image
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Fire Detection System",
    page_icon="🔥",
    layout="centered"
)

# Application title
st.title("Fire v/s No Fire Detection System (A project by Om Satyawan Pathak)")

st.write(
    "Upload an image to detect whether it contains fire or not "
    "using a Convolutional Neural Network (CNN)."
)

st.divider()

st.write("Visit my profile website[Visit my profile](https://ospprofilewebsite.vercel.app/) to view my projects.")

st.divider()

# Load the trained model
@st.cache_resource
def load_model():
    model_path = Path(__file__).resolve().parent / "Fire_Detection_Model.pkl"
    return joblib.load(model_path)

model = load_model()

# Image uploader
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

# Classification function
def predict_fire(img):

    # Convert image to RGB
    img = img.convert("RGB")

    # Convert image into numpy array
    input_image = np.array(img)

    # Resize image
    input_image_resized = cv2.resize(
        input_image, (128, 128)
    )

    # Scale pixel values
    input_image_scaled = input_image_resized / 255.0

    # Reshape image for CNN prediction
    input_image_reshaped = np.reshape(
        input_image_scaled, (1, 128, 128, 3)
    )

    # Make prediction
    prediction = model.predict(
        input_image_reshaped, verbose=0
    )

    # Extract probability
    probability = float(prediction[0][0])

    return probability


# Display uploaded image
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.subheader("Uploaded Image")

    st.image(
        image,
        caption="Image selected for classification",
    )

    # Classification button
    if st.button("Classify Image", type="primary"):

        with st.spinner("Analyzing image..."):

            probability = predict_fire(image)

            st.divider()

            st.subheader("Classification Result")

            if probability > 0.5:

                st.error("Fire Detected!")

            else:

                st.success("No Fire Detected!")

            st.write(
                f"Fire Probability: {probability * 100:.2f}%"
            )

            st.progress(probability)

            if probability > 0.5:
                st.warning(
                    "The CNN model predicts that this image "
                    "contains fire."
                )
            else:
                st.info(
                    "The CNN model predicts that this image "
                    "does not contain fire."
                )

else:

    st.info("Please upload an image to get started.")
