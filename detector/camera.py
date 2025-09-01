import cv2

class Camera:
    def __init__(self, index=0):
        self.cap = cv2.VideoCapture(index)

    def leer_frame(self):
        ret, frame = self.cap.read()
        return ret, frame

    def liberar(self):
        self.cap.release()
        cv2.destroyAllWindows()

