import cv2
import csv
from datetime import datetime
import os

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model/face_model.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

registered_users = [d for d in os.listdir("dataset") if os.path.isdir(os.path.join("dataset", d))]

def mark_attendance(user_id, status):
    with open("attendance.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([user_id, status, datetime.now()])

def recognize_face(status):
    cam = cv2.VideoCapture(0)
    recognized = False

    while True:
        ret, img = cam.read()
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x,y,w,h) in faces:
            id_, confidence = recognizer.predict(gray[y:y+h, x:x+w])
            id_str = str(id_)

            if confidence < 70 and id_str in registered_users:
                mark_attendance(id_str, status)
                cam.release()
                cv2.destroyAllWindows()
                return True, f"User {id_str} recognized, attendance marked."
            else:
                cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255), 2)
                cv2.putText(img, "Invalid User", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)

        cv2.imshow("Face Recognition", img)
        if cv2.waitKey(1) == 5:
            break

    cam.release()
    cv2.destroyAllWindows()
    if not recognized:
        return False, "No recognized user found."
