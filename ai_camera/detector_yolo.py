from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

VEHICLE_CLASSES = [2, 3, 5, 7]  
# car=2, motorcycle=3, bus=5, truck=7

def detect_sticker_yolo(frame):
    results = model(frame, conf=0.4)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            if label == "car":
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                return frame[y1:y2, x1:x2], (x1, y1, x2-x1, y2-y1)
            if cls not in VEHICLE_CLASSES:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            vehicle = frame[y1:y2, x1:x2]
            h, w, _ = vehicle.shape
            sticker = vehicle[int(h*0.2):int(h*0.5), int(w*0.3):int(w*0.7)]

            return sticker, (x1, y1, x2-x1, y2-y1)

    return None, None
