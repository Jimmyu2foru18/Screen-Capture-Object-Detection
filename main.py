import cv2
import numpy as np
from PIL import ImageGrab
import time
import pyautogui

# Define class names here based on yolo configuration file (names.txt)
classes = ['person', 'bicycle', 'car',...]  # replace with your classes

def main():
    net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
    layer_names = net.getLayerNames()
    output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]
    
    while True:
        try:
            # Capture the screen
            img = ImageGrab.grab(bbox=(0, 0, 800, 640))  
            
            # Convert image to numpy array and process it through YOLO
            img_np = np.array(img)  
            img_np = cv2.cvtColor(img_np, cv2.COLOR_BGR2RGB)
    
            height, width, channels = img_np.shape
            
            blob = cv2.dnn.blobFromImage(img_np, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
            net.setInput(blob)
            layerOutputs = net.forward(output_layers)
    
            boxes = []
            confidences = []
            class_ids = []
            
            for output in layerOutputs:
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
            
            indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)    
            
            for i in range(len(boxes)):
                if i in indexes:
                    label = str(classes[class_ids[i]])
                    cv2.rectangle(img_np, (boxes[i][0], boxes[i][1]), 
                                  (boxes[i][0] + boxes[i][2], boxes[i][1] + boxes[i][3]), color=(0, 255, 0), thickness=2)
                    cv2.putText(img_np, label, (boxes[i][0], boxes[i][1] - 5), 
                                cv2.FONT_HERSHEY_SIMPLEX, 1, color=(0, 255, 0), thickness=2)
            
            # Display the image
            cv2.imshow("Image", img_np)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        except Exception as e:
            print(f"Error occurred: {str(e)}")
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
