@echo off
echo Starting Screen Capture Object Detection...
echo.
echo Make sure you have downloaded the YOLO model files:
echo - yolov3.weights
echo - yolov3.cfg
echo.
echo Press any key to continue or Ctrl+C to cancel...
pause >nul

echo.
echo Running object detection...
python main.py --resolution 800x600

echo.
echo Application finished. Press any key to exit...
pause >nul