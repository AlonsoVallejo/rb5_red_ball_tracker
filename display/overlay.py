import cv2

def draw_circle(frame, center, radius=20, color=(0, 255, 0)):
    """
    Draw a circle and position label on the frame at the given center.
    Only draws if center is not None.
    """
    if center:
        cv2.circle(frame, center, radius, color, 2)
        label = f"point position: ({center[0]}, {center[1]})"
        cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)