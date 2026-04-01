import cv2
import numpy as np
from ultralytics import YOLO


# -------- RED COLOR DETECTION -------- #
def is_red_car(roi):
    if roi is None or roi.size == 0:
        return False

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    lower_red1 = np.array([0, 70, 50])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 70, 50])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    red_mask = mask1 + mask2

    red_ratio = np.sum(red_mask > 0) / (roi.shape[0] * roi.shape[1])

    return red_ratio > 0.2


# -------- TRAFFIC ANALYZER -------- #
class TrafficAnalyzer:
    def __init__(self, model_path="yolov8n.pt"):
        self.model = YOLO(model_path)

    def process_frame(self, frame):
        output = frame.copy()

        stats = {
            "cars": 0,
            "red_cars": 0,
            "buses": 0,
            "trucks": 0,
            "people": 0
        }

        results = self.model(frame, verbose=False)

        for result in results:
            if result.boxes is None:
                continue

            for box in result.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                label = self.model.names[cls_id]

                if conf < 0.35:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Safe cropping
                h, w = frame.shape[:2]
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(w - 1, x2), min(h - 1, y2)

                if x2 <= x1 or y2 <= y1:
                    continue

                # -------- OBJECT TYPES -------- #
                if label == "car":
                    stats["cars"] += 1

                    roi = frame[y1:y2, x1:x2]
                    is_red = is_red_car(roi)

                    if is_red:
                        stats["red_cars"] += 1
                        color = (0, 0, 255)
                        text = f"Red Car {conf:.2f}"
                    else:
                        color = (255, 0, 0)
                        text = f"Car {conf:.2f}"

                elif label == "bus":
                    stats["buses"] += 1
                    color = (0, 255, 255)
                    text = f"Bus {conf:.2f}"

                elif label == "truck":
                    stats["trucks"] += 1
                    color = (255, 0, 255)
                    text = f"Truck {conf:.2f}"

                elif label == "person":
                    stats["people"] += 1
                    color = (0, 255, 0)
                    text = f"Person {conf:.2f}"

                else:
                    continue

                # Draw box
                cv2.rectangle(output, (x1, y1), (x2, y2), color, 2)
                cv2.putText(output, text, (x1, y1 - 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

        return output, stats