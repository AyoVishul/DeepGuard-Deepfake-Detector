import cv2

def extract_frames(video_path, max_frames=50):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return []

    frames = []
    count = 0

    while cap.isOpened() and count < max_frames:

        ret, frame = cap.read()

        if not ret:
            break

        frames.append(frame)
        count += 1

    cap.release()

    return frames