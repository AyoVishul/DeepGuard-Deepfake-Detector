import torch
import numpy as np
from utils import preprocess

def detect_video(frames, model):

    if len(frames) == 0:
        return "No frames extracted", 0.0

    scores = []

    for frame in frames:

        tensor = preprocess(frame)

        with torch.no_grad():
            output = model(tensor)

        prob = torch.softmax(output, dim=1)

        score = prob.max().item()   # take highest probability

        scores.append(score)

    avg_score = float(np.mean(scores))

    confidence = avg_score * 100

    if avg_score > 0.6:
        result = "Likely Real Video"
    else:
        result = "Potential Deepfake"

    return result, confidence