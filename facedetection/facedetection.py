# HumanFaceDetection using pretrained model

import cv2
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Determine the directory of the current script to load cascade files relative to it
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Read variables from environment or use defaults
CAMERA_INDEX = int(os.getenv("CAMERA_INDEX", 0))
HAAR_FACE_CASCADE = os.getenv("HAAR_FACE_CASCADE", "haarcascade_frontalface_default.xml")
HAAR_EYE_CASCADE = os.getenv("HAAR_EYE_CASCADE", "haarcascade_eye.xml")

# Resolve absolute paths for the cascade files
face_cascade_path = os.path.join(BASE_DIR, HAAR_FACE_CASCADE)
eye_cascade_path = os.path.join(BASE_DIR, HAAR_EYE_CASCADE)

# Initialize the Haar cascade classifiers for face and eye detection
eye_cascade = cv2.CascadeClassifier(eye_cascade_path)
haar_cascade = cv2.CascadeClassifier(face_cascade_path)

if eye_cascade.empty():
    print(f"Error loading eye cascade from: {eye_cascade_path}")
if haar_cascade.empty():
    print(f"Error loading face cascade from: {face_cascade_path}")

# Initialize video capture object to read from the specified camera index
cam = cv2.VideoCapture(CAMERA_INDEX)


def detect_eyes(img):
    """
    Detects eyes in the given image using the eye cascade classifier and draws white rectangles around them.

    Args:
        img (numpy.ndarray): The input image in which eyes are to be detected.

    Returns:
        numpy.ndarray: A copy of the input image with rectangles drawn around detected eyes.
    """
    eye_img = img.copy()
    # Detect eyes in the image with specified scale factor and minimum neighbors
    eye_rect = eye_cascade.detectMultiScale(eye_img, scaleFactor=1.2, minNeighbors=2)

    # Draw white rectangles around each detected eye
    for (x, y, w, h) in eye_rect:
        cv2.rectangle(eye_img, (x, y), (x + w, y + h), (255, 255, 255), 2)

    return eye_img


# Main loop to continuously capture frames from the camera and perform face and eye detection
while True:
    ret, img = cam.read()
    if not ret:
        # If frame not captured properly, print error and exit loop
        print("Failed to grab frame. Is the camera index correct and available?")
        break

    # Convert the captured frame to grayscale for face detection
    grayImg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale image using the face cascade classifier
    face = haar_cascade.detectMultiScale(grayImg, 1.3, 4)

    # Draw red rectangles around each detected face
    for (x, y, w, h) in face:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Detect eyes and draw rectangles on the original image
    img = detect_eyes(img)

    # Display the resulting frame with detections
    cv2.imshow("face detection", img)

    # Wait for 97 milliseconds for a key press; if 'a' is pressed, exit the loop
    key = cv2.waitKey(97)
    if key == ord('a'):
        break

# Release the video capture object and close all OpenCV windows
cam.release()
cv2.destroyAllWindows()
