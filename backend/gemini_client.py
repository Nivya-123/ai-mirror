# backend/gemini_client.py

import requests

def generate_avatar(face_path):
    # Replace with your actual Gemini endpoint and API key
    GEMINI_API_URL = "https://api.gemini.com/v1/avatar"  # example
    API_KEY ='AIzaSyBL46Txtt5GhsAKQU9zTVdSR-FMIVucbgY'

    files = {"file": open(face_path, "rb")}
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.post(GEMINI_API_URL, headers=headers, files=files)
        response.raise_for_status()
        data = response.json()  # assuming API returns JSON with 'url'
        return data
    except Exception as e:
        print("❌ Gemini API error:", e)
        return {}
