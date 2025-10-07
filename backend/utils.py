import cv2

# Load OpenCV face cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def detect_face(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    if len(faces) == 0:
        return None

    # Take first face detected
    x, y, w, h = faces[0]
    face_crop = img[y:y+h, x:x+w]
    cv2.imwrite("face_crop.jpg", face_crop)
    return "face_crop.jpg"
