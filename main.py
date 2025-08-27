from camera.capture import Camera
from processing.color_filter import apply_red_mask
from processing.contour_detector import find_valid_contours
from processing.tracker import get_largest_contour, get_contour_center
from display.overlay import draw_circle
from config.settings import *

import cv2

def main():
    """
    Main application loop:
    - Captures frames from the camera
    - Applies red color mask
    - Finds and tracks the largest red point contour
    - Draws overlays and status labels
    - Displays the result in a window
    - Exits on 'q' key or camera failure
    """
    cam = Camera(CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT)

    while True:
        frame = cam.get_frame()
        if frame is None:
            break

        mask = apply_red_mask(frame)
        contours = find_valid_contours(mask, MIN_CONTOUR_AREA)
        largest = get_largest_contour(contours)
        center = get_contour_center(largest)

        draw_circle(frame, center)
        if center is None:
            cv2.putText(
                frame,
                "point not detected",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )
        cv2.imshow("Red point Tracker", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()