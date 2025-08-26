import cv2

class Camera:
    """
    Camera class for handling video capture from a webcam.
    """

    def __init__(self, index=0, width=640, height=480):
        """
        Initialize the camera with the given index and resolution.
        """
        self.cap = cv2.VideoCapture(index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def get_frame(self):
        """
        Capture and return a single frame from the camera.
        Returns None if capture fails.
        """
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        """
        Release the camera resource.
        """
        self.cap.release()