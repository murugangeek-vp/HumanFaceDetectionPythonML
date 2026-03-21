# Human Face Detection

This project uses OpenCV Haar Cascades face and eye detection pretrained model and to perform realtime human face and eye detection from your camera stream.
<img width="728" height="554" alt="image" src="https://github.com/user-attachments/assets/6af2c5e3-cbb4-4e26-8fd6-e51fec0d45d2" />

<img width="797" height="606" alt="image" src="https://github.com/user-attachments/assets/a4d2742a-3e3b-467d-9ad4-0fbe83ccb9fd" />
Demo video - 


https://github.com/user-attachments/assets/cca78151-31dd-4c9d-b5d0-33039c884286


## Prerequisites

- Python 3
- A physical or virtual webcam

## Installation

1. It is recommended to use a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # on Windows
   ```
2. Install the necessary dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

You can customize the face detection script by editing the `.env` file in the project root:

- `CAMERA_INDEX`: The index of your camera device (default: `0`).
- `HAAR_FACE_CASCADE`: The filename for the face Haar cascade XML.
- `HAAR_EYE_CASCADE`: The filename for the eye Haar cascade XML.

## Usage

To start the face detection script, simply run:

```bash
python facedetection/facedetection.py
```

- When the camera activates, it will draw **red** rectangles around faces and **white** rectangles around eyes.
- Press `a` on your keyboard to exit the application properly.
