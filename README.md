# Screen Capture & Object Detection

This repository contains a Python script that captures the screen using **PyAutoGUI** 
and performs real-time object detection and tracking with the **YOLO** algorithm. 
It leverages **OpenCV**, **NumPy**, and **Pillow** to process images and display detection results.

---

## Features

- Capture a specific area of the screen in real-time.
- Detect and track objects using YOLO.
- Display annotated frames with bounding boxes around detected objects.
- Simple interface with the option to quit by pressing `q`.

---
## Repository Structure

```bash
Screen-Capture-Object-Detection/  
├── main.py              # Main script to capture screen and perform detection  
├── requirements.txt     # Python dependencies  
└── README.md            # Project documentation
```

## Requirements

To run this project, you will need the following Python libraries:

```bash
PyAutoGUI==0.1.23
numpy==1.20.2
opencv-python==4.5.3.56
Pillow==8.4.0
```

You can install all dependencies at once with:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the script in your Python environment:

```bash
python main.py
```

- The script will start capturing the screen and perform object detection.
- Press `q` at any time to quit the program gracefully.

---

## How It Works

- The script captures screenshots of a predefined screen region using PyAutoGUI.
- It processes each frame with the YOLO model to detect objects.
- Detected objects are highlighted with bounding boxes and labels.
- The processed frames are displayed in a window using OpenCV.

---

## Limitations

- PyAutoGUI's screen capture can be slow or incompatible in certain environments 
- (some IDEs or remote desktop sessions).
- For more advanced or efficient screen capture and object detection, consider using OpenCV’s 
- native screen capturing or dedicated video capture tools.
- YOLO model performance depends on your hardware capabilities.

---