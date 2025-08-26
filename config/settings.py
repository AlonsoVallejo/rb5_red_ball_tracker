import numpy as np

# HSV color ranges for detecting red color in the image
HSV_RANGES = {
    'lower_red1': np.array([0, 120, 70]),
    'upper_red1': np.array([10, 255, 255]),
    'lower_red2': np.array([170, 120, 70]),
    'upper_red2': np.array([180, 255, 255])
}

# Camera and detection settings
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
MIN_CONTOUR_AREA = 500