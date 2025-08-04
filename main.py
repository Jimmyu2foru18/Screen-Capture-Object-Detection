import cv2 
import numpy as np
import time
import pyautogui
import argparse
import configparser
import logging
from typing import List, Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ObjectDetector:
    def __init__(self, config_path: str = 'config.ini'):
        # Fixed missing colon in method definition
        self.config = self._load_config(config_path)
        self.net = self._initialize_network()
        self.classes = self._load_class_names()

    def _load_config(self, path: str) -> configparser.ConfigParser:
        config = configparser.ConfigParser()
        try:
            config.read(path)
            return config
        except Exception as e:
            logger.error(f"Failed to load config: {e}")
            raise

    def _initialize_network(self):
        try:
            weights = self.config.get('Model', 'weights_path')
            cfg = self.config.get('Model', 'config_path')
            net = cv2.dnn.readNet(weights, cfg)
            net.setPreferableBackend(cv2.dnn.DNN_BACKEND_CUDA)
            net.setPreferableTarget(cv2.dnn.DNN_TARGET_CUDA)
            return net
        except Exception as e:
            logger.error(f"Network initialization failed: {e}")
            raise

    def _load_class_names(self) -> List[str]:
        try:
            with open(self.config.get('Model', 'names_path'), 'r') as f:
                return f.read().strip().split('\n')
        except Exception as e:
            logger.error(f"Failed to load class names: {e}")
            raise

    def detect_objects(self, frame):
        blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416), swapRB=True, crop=False)
        self.net.setInput(blob)
        outputs = self.net.forward(self.net.getUnconnectedOutLayersNames())
        return self._process_outputs(outputs, frame.shape)

    def _process_outputs(self, outputs, shape):
        boxes = []
        confidences = []
        class_ids = []
        height, width = shape[:2]
        
        for output in outputs:
            for detection in output:
                scores = detection[5:]
                class_id = np.argmax(scores)
                confidence = scores[class_id]
                if confidence > 0.5:  
                    center_x = int(detection[0] * width)
                    center_y = int(detection[1] * height)
                    w = int(detection[2] * width)
                    h = int(detection[3] * height)
                    
                    x = int(center_x - w / 2)
                    y = int(center_y - h / 2)
                    
                    boxes.append([x, y, w, h])
                    confidences.append(float(confidence))
                    class_ids.append(class_id)
        return boxes, confidences, class_ids

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', default='config.ini', help='Path to config file')
    parser.add_argument('--resolution', default='800x600', help='Screen capture resolution')
    args = parser.parse_args()

    try:
        detector = ObjectDetector(args.config)
        width, height = map(int, args.resolution.split('x'))

        while True:
            start_time = time.time()
            
            # Capture screen using pyautogui
            screen = pyautogui.screenshot(region=(0, 0, width, height))
            frame = np.array(screen)
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            boxes, confidences, class_ids = detector.detect_objects(frame)
            
            # Apply Non-Maximum Suppression
            indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
            
            # Draw detections with configurable parameters
            if len(indexes) > 0:
                for i in indexes.flatten():
                    x, y, w, h = boxes[i]
                    label = str(detector.classes[class_ids[i]])
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(frame, label, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Display the image
            cv2.imshow("Object Detection", frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

            logger.debug(f"FPS: {1/(time.time()-start_time):.2f}")

    except KeyboardInterrupt:
        logger.info("Exiting...")
    except Exception as e:
        logger.error(f"Critical error: {e}")
    finally:
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
