import cv2

def find_valid_contours(mask, min_area=500):
    """
    Find and return contours in the mask that are larger than min_area.
    """
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return [cnt for cnt in contours if cv2.contourArea(cnt) > min_area]