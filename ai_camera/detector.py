import cv2

def detect_sticker(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edged = cv2.Canny(blur, 50, 150)

    contours, _ = cv2.findContours(
        edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)

        # กรองเฉพาะกรอบที่ขนาดเหมาะสม
        if 80 < w < 300 and 40 < h < 150:
            return frame[y:y+h, x:x+w], (x, y, w, h)

    return None, None
