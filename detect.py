import cv2
from PIL import Image
import numpy as np
import tempfile


# IMAGE DETECTION (Demo Mode)
def detect_image(uploaded_image):

    image = Image.open(uploaded_image)
    frame = np.array(image)

    # Dummy box
    cv2.rectangle(frame, (50, 50), (250, 250), (0, 255, 0), 2)
    cv2.putText(
        frame,
        "Demo Object 95%",
        (50, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    detected_objects = [
        {
            "label": "Demo Object",
            "confidence": 95.0
        }
    ]

    return frame, detected_objects


# VIDEO DETECTION (Demo Mode)
def detect_video(uploaded_video):

    temp_video = tempfile.NamedTemporaryFile(delete=False)
    temp_video.write(uploaded_video.read())

    cap = cv2.VideoCapture(temp_video.name)

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        cv2.rectangle(frame, (50, 50), (250, 250), (255, 0, 0), 2)
        cv2.putText(
            frame,
            "Demo Detection",
            (50, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 0),
            2
        )

        yield frame

    cap.release()


# WEBCAM DETECTION (Demo Mode)
def detect_webcam():

    cap = cv2.VideoCapture(0)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        cv2.rectangle(frame, (50, 50), (250, 250), (0, 0, 255), 2)
        cv2.putText(
            frame,
            "Live Demo Detection",
            (50, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        yield frame

    cap.release()
