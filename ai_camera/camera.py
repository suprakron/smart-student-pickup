import cv2
from ocr_easy import read_sticker_easy
from stable_code import get_stable_code
from api_client import send_vehicle_code
from vehicle_tracker import is_new_vehicle

def start_camera():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        h, w, _ = frame.shape
        x, y, ww, hh = int(w*0.3), int(h*0.3), int(w*0.4), int(h*0.2)

        sticker_img = frame[y:y+hh, x:x+ww]
        cv2.rectangle(frame, (x, y), (x+ww, y+hh), (0,255,0), 2)

        raw_code = read_sticker_easy(sticker_img)
        stable = get_stable_code(raw_code)

        if stable:
            cv2.putText(
                frame,
                f"ID: {stable}",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0,255,0),
                2
            )
            print("OCR:", stable)

            # ⭐ ส่วนสำคัญ
            if is_new_vehicle(stable):
                result = send_vehicle_code(stable)
                print("API Result:", result)

        cv2.imshow("OCR Test", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_camera()
