import streamlit as st
import requests

st.title("🐔 Chicken Disease Classifier")

uploaded_file = st.file_uploader(
    "Upload image",
    type=["jpg", "jped", "png"]
)

if uploaded_file is not None:
    st.image(uploaded_file,
             caption="Uploaded Chicken-fecal Image",)
    if st.button("Classify"):
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        response = requests.post(
            "http://localhost:8080/predict",
            files=files
        )

        prediction = response.json()[0]["image"]
        st.subheader("Prediction Result")

        if prediction == "Healthy":
            st.success("✅ Healthy Chicken")

        else:
            st.error("🦠 Coccidiosis Detected")