import cv2
import numpy as np


def preprocess_car_region(car_crop):
    """
    Focus on center area of the car crop to reduce background noise.
    """
    if car_crop is None or car_crop.size == 0:
        return None

    h, w = car_crop.shape[:2]

    # Take center 70% region
    x1 = int(w * 0.15)
    x2 = int(w * 0.85)
    y1 = int(h * 0.20)
    y2 = int(h * 0.80)

    center_crop = car_crop[y1:y2, x1:x2]

    if center_crop.size == 0:
        return car_crop

    return center_crop


def is_blue_car(car_crop, blue_threshold=0.12):
    """
    Detect if a car is blue using HSV masking.
    Returns:
        is_blue (bool), blue_ratio (float)
    """
    processed = preprocess_car_region(car_crop)
    if processed is None or processed.size == 0:
        return False, 0.0

    hsv = cv2.cvtColor(processed, cv2.COLOR_BGR2HSV)

    # Blue range in HSV (can be tuned)
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([140, 255, 255])

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Optional: clean up noise
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    blue_pixels = np.sum(mask > 0)
    total_pixels = mask.shape[0] * mask.shape[1]

    if total_pixels == 0:
        return False, 0.0

    blue_ratio = blue_pixels / total_pixels

    return blue_ratio > blue_threshold, blue_ratio
