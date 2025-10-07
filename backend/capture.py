import cv2

# Open webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("AI Mirror Preview", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        cv2.imwrite("face.jpg", frame)  # saves face image locally
        print("Captured face.jpg")
    elif key == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
