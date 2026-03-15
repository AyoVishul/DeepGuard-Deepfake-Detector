import streamlit as st
import tempfile
from frame_extractor import extract_frames
from model_loader import load_model
from detector import detect_video

st.title("DeepGuard - Deepfake Video Detection")

st.write("Upload a video and the system will analyze whether it may be a deepfake.")

uploaded_file = st.file_uploader("Upload Video", type=["mp4","avi","mov"])

if uploaded_file is not None:

    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(uploaded_file.read())

    st.video(uploaded_file)

    if st.button("Analyze Video"):

        st.write("Loading AI model...")
        model = load_model()

        st.write("Extracting frames...")
        frames = extract_frames(tfile.name)

        st.write(f"{len(frames)} frames extracted")

        st.write("Running deepfake detection...")

        result, score = detect_video(frames, model)

        st.subheader("Result")

        st.write("Prediction:", result)
        st.write("Confidence:", round(score,2), "%")