from frame_extractor import extract_frames
from model_loader import load_model
from detector import detect_video

def main():

    video_path = input("Enter video path: ").strip().replace('"','')

    print("Loading pretrained deep learning model...")
    model = load_model()

    print("Extracting frames...")
    frames = extract_frames(video_path)

    if len(frames) == 0:
        print("No frames extracted. Check video path.")
        return

    print(f"{len(frames)} frames extracted.")

    print("Running deepfake detection...")

    result, score = detect_video(frames, model)

    print("----- RESULT -----")
    print("Prediction:", result)
    print("Confidence:", round(score,2), "%")

if __name__ == "__main__":
    main()