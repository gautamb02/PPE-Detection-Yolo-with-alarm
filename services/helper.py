import cv2
import numpy as np
from ultralytics import YOLO
import torch

# Load the YOLO model
model = YOLO("weights/yolo.pt")

temp = torch.cuda.is_available()
print(temp)

# Define class names
class_names = {
    0: 'boots', 1: 'gloves', 2: 'hardhat', 3: 'no_boots',
    4: 'no_gloves', 5: 'no_hardhat', 6: 'no_vest', 7: 'person', 8: 'vest'
}

class_colors = {
    0: (0, 255, 0),  # boots
    1: (0, 255, 0),  # gloves
    2: (0, 255, 0),  # hardhat
    3: (0, 0, 255),  # no_boots
    4: (0, 0, 255),  # no_gloves
    5: (0, 0, 255),  # no_hardhat
    6: (0, 0, 255),  # no_vest
    7: (255, 0, 0),  # person
    8: (0, 255, 0),  # vest
}

def run_yolo_detection(frame, checkbox_states):
    # Check if there are any True values in checkbox_states
    if not any(checkbox_states.values()):
        return frame, True

    status = True
    # Run YOLO model on the frame
    results = model(frame, conf=0.4, iou=0.4,verbose=False)

    if results:
        for result in results:  # Adjust if results is a list
            boxes = result.boxes.xyxy.cpu().numpy()  # Ensure it is a numpy array
            labels = result.boxes.cls.cpu().numpy()  # Ensure it is a numpy array

            for box, label in zip(boxes, labels):
                class_id = int(label)
                class_name = class_names[class_id]

                # Check if the detected class should be processed based on checkbox_states
                if class_name in checkbox_states and checkbox_states[class_name]:
                    x1, y1, x2, y2 = map(int, box[:4])  # Extract bounding box coordinates
                    color = class_colors.get(class_id, (0, 0, 255))  # Get color for the class, default to red
                    label_text = class_name  # Get class name

                    # Draw the bounding box and label only if the class is selected
                    if checkbox_states[class_name]:
                        # Draw the bounding box
                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                        # Draw the label background
                        (label_width, label_height), baseline = cv2.getTextSize(
                            label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1
                        )
                        cv2.rectangle(
                            frame,
                            (x1, y1 - label_height - 10),
                            (x1 + label_width, y1),
                            color,
                            -1,
                        )

                        # Draw the label text
                        cv2.putText(
                            frame,
                            label_text,
                            (x1, y1 - 5),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            (255, 255, 255),
                            1,
                        )

                    # Check for specific classes and return False if found
                    if class_name in ['no_boots', 'no_gloves', 'no_hardhat', 'no_vest']:
                        status = False

    return frame, status
# Example usage
if __name__ == '__main__':
    checkbox_states = {
        'boots': True,
        'gloves': True,
        'hardhat': False,
        'no_boots': True,
        'no_gloves': True,
        'no_hardhat': False,
        'no_vest': True,
        'person': True,
        'vest': True
    }

    cap = cv2.VideoCapture(0)

    while True:
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                processed_frame, detection_status = run_yolo_detection(frame, checkbox_states)
                print(detection_status)
                cv2.imshow('YOLO Detection', processed_frame)
                print(f"Detection Status: {detection_status}")

        # Exit the loop when 'q' key is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
