import cv2
import numpy as np
from config.settings import HSV_RANGES

def apply_red_mask(frame):
    """
    Apply a mask to the frame to isolate red regions using HSV color ranges.
    Returns the combined mask for both red ranges.
    """
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask1 = cv2.inRange(hsv, HSV_RANGES['lower_red1'], HSV_RANGES['upper_red1'])
    mask2 = cv2.inRange(hsv, HSV_RANGES['lower_red2'], HSV_RANGES['upper_red2'])
    return cv2.bitwise_or(mask1, mask2)