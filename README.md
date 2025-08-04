# Screen Capture & Object Detection

This repository contains a professional-grade Python application that captures the screen using **PyAutoGUI** 
and performs real-time object detection and tracking with the **YOLO** algorithm. 
It leverages **OpenCV**, **NumPy**, and **Pillow** to process images and display detection results.

---

## ✨ Features

- 🖥️ **Real-time screen capture** with configurable resolution
- 🎯 **YOLO-based object detection** with GPU acceleration support
- 📊 **Configurable detection parameters** via config file
- 🚀 **Performance optimizations** with FPS monitoring
- 🧪 **Comprehensive testing** infrastructure
- 📝 **Professional logging** and error handling
- ⚙️ **Command-line interface** with argument parsing

---

## 📁 Repository Structure

```bash
Screen-Capture-Object-Detection/  
├── main.py              # Main application with ObjectDetector class
├── config.ini           # Configuration file for model and detection settings
├── requirements.txt     # Python dependencies  
├── test_detection.py    # Unit tests for project validation
├── coco.names          # COCO dataset class names
├── run.bat             # Batch script for easy execution
└── README.md           # Project documentation
```

## 🔧 Requirements & Setup

### Python Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

Required packages:
- `opencv-python` - Computer vision library
- `numpy` - Numerical computing
- `PyAutoGUI` - Screen capture functionality  
- `Pillow` - Image processing

### YOLO Model Files

You'll need to download YOLO model files:

1. **YOLOv3 weights**: Download `yolov3.weights` from [official YOLO website](https://pjreddie.com/darknet/yolo/)
2. **YOLOv3 config**: Download `yolov3.cfg` from the same source
3. **Class names**: `coco.names` is included in this repository

Place these files in the project root directory.

---

## 🚀 Usage

### Basic Usage

```bash
python main.py
```

### Advanced Usage with Options

```bash
# Custom resolution
python main.py --resolution 1280x720

# Custom config file
python main.py --config custom_config.ini

# Combined options
python main.py --resolution 1920x1080 --config production.ini
```

### Configuration

Edit `config.ini` to customize:

```ini
[Model]
weights_path = yolov3.weights
config_path = yolov3.cfg
names_path = coco.names

[Detection]
confidence_threshold = 0.6
nms_threshold = 0.4

[Performance]
use_gpu = true
frame_skip = 1

[Display]
draw_boxes = true
show_fps = true
```

---

## 🧪 Testing

Run the test suite to validate the project:

```bash
python -m unittest test_detection.py -v
```

---

## 🔍 How It Works

1. **Screen Capture**: Uses PyAutoGUI to capture specified screen regions
2. **Preprocessing**: Converts images to the format required by YOLO
3. **Object Detection**: Processes frames through the YOLO neural network
4. **Post-processing**: Applies Non-Maximum Suppression to filter detections
5. **Visualization**: Draws bounding boxes and labels on detected objects
6. **Display**: Shows the processed frames in real-time with OpenCV

---

## 🎮 Controls

- Press `q` to quit the application gracefully
- The application displays FPS information for performance monitoring
- Detection confidence and NMS thresholds can be adjusted in `config.ini`

---

## ⚠️ Limitations & Notes

- **YOLO Model Files**: You must download YOLOv3 weights and config files separately
- **GPU Support**: CUDA-enabled GPU recommended for optimal performance
- **Screen Capture**: PyAutoGUI may have compatibility issues in some environments (VMs, remote desktop)
- **Python Version**: Tested with Python 3.8+ (some dependencies may not work with Python 3.13)
- **Performance**: Detection speed depends on hardware capabilities and screen resolution

---

## 🚀 Performance Tips

1. **Enable GPU acceleration** by setting `use_gpu = true` in config.ini
2. **Reduce screen capture resolution** for better FPS
3. **Adjust confidence threshold** to filter out weak detections
4. **Use frame skipping** for less powerful hardware

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---