import cv2
from detector.face_manager import FaceManager
from detector.recognizer import Recognizer
from detector.camera import Camera

def main():
    face_manager = FaceManager("data/known_faces")
    encodings, names = face_manager.get_encodings()

    recognizer = Recognizer(encodings, names)
    camara = Camera()

    while True:
        ret, frame = camara.leer_frame()
        if not ret:
            break

        pequeño = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb = cv2.cvtColor(pequeño, cv2.COLOR_BGR2RGB)

        resultados = recognizer.reconocer(rgb)

        for nombre, ubicacion in resultados:
            top, right, bottom, left = ubicacion
            top *= 4; right *= 4; bottom *= 4; left *= 4

            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, nombre, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

        cv2.imshow("Detector de Personas", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camara.liberar()

if __name__ == "__main__":
    main()

