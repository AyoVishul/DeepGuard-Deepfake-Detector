DeepGuard – Deepfake Video Detection
DeepGuard is a prototype system developed as part of the Design Thinking and Innovation Project.
The goal of the project is to explore how machine learning and computer vision can be used to detect manipulated or AI-generated videos (deepfakes).
Deepfake videos are becoming increasingly common due to the availability of generative AI tools. These videos can spread misinformation or be used for fraud. This project attempts to build a simple detection pipeline that analyzes frames from a video and estimates whether the content might be manipulated.

Project Overview

The system works by processing a video in multiple steps:
The user uploads a video file.
The system extracts frames from the video.
Each frame is preprocessed and passed through a pretrained convolutional neural network (CNN).
Predictions from multiple frames are combined.
A final prediction and confidence score are shown to the user.

