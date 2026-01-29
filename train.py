import cv2
import numpy as np
import os

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

for user in os.listdir("dataset"):
    user_path = os.path.join("dataset", user)
    for img_name in os.listdir(user_path):
        img_path = os.path.join(user_path, img_name)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        faces.append(img)
        labels.append(int(user))

recognizer.train(faces, np.array(labels))

os.makedirs("model", exist_ok=True)
recognizer.save("model/face_model.yml")

print("Training completed successfully")
