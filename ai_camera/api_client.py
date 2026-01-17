import requests
from datetime import datetime

API_URL = "http://localhost:8000/api/vehicle/detect"


def send_vehicle_code(vehicle_code: str):
    payload = {
        "vehicle_code": vehicle_code,
        "detected_at": datetime.utcnow().isoformat(),
    }

    try:
        res = requests.post(API_URL, json=payload, timeout=3)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        print("API Error:", e)
        return None
