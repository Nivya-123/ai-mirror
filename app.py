from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
from backend.utils import detect_face

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "🚀 AI Mirror Backend Running"}

@app.post("/upload_face")
async def upload_face(file: UploadFile = File(...)):
    contents = await file.read()
    npimg = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if img is None:
        return {"error": "❌ Could not read image"}

    # Detect faces
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        return {"error": "❌ No face detected"}

    for (x, y, w, h) in faces:
        face_crop = img[y:y+h, x:x+w]
        cv2.imwrite("face_crop.jpg", face_crop)
        break

    return {"message": "✅ Face cropped", "output": "face_crop.jpg"}
