import cv2
import pytesseract

def read_sticker_number(sticker_img):
    gray = cv2.cvtColor(sticker_img, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

    config = "--psm 7 -c tessedit_char_whitelist=0123456789"
    text = pytesseract.image_to_string(thresh, config=config)

    return text.strip()
