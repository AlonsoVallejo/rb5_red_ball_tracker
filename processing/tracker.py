import cv2

def get_largest_contour(contours):
    """
    Return the largest contour by area from a list of contours.
    Returns None if the list is empty.
    """
    if not contours:
        return None
    return max(contours, key=cv2.contourArea)

def get_contour_center(contour):
    """
    Calculate and return the center (cx, cy) of a contour using image moments.
    Returns None if the contour area is zero.
    """
    M = cv2.moments(contour)
    if M["m00"] == 0:
        return None
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])
    return (cx, cy)