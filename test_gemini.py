# test_gemini.py

from backend.gemini_client import generate_avatar
import requests
import cv2
import numpy as np

def main():
    # Step 1: Call Gemini to generate avatar
    result = generate_avatar("face_crop.jpg")  # should return dict, e.g., {"url": "..."}
    
    if "url" not in result:
        print("❌ No URL returned from Gemini")
        return
    
    avatar_url = result["url"]
    print("✅ Avatar URL:", avatar_url)

    # Step 2: Download avatar image
    try:
        response = requests.get(avatar_url)
        response.raise_for_status()
    except Exception as e:
        print("❌ Failed to download avatar:", e)
        return

    # Step 3: Convert downloaded bytes to OpenCV image
    img_array = np.frombuffer(response.content, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    if img is None:
        print("❌ Failed to decode image")
        return

    # Step 4: Display avatar
    cv2.imshow("Cyberpunk Avatar", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Step 5: Save avatar locally
    cv2.imwrite("avatar.png", img)
    print("✅ Avatar saved as avatar.png")

if __name__ == "__main__":
    main()


