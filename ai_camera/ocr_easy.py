import easyocr

reader = easyocr.Reader(['en'], gpu=False)

def read_sticker_easy(img):
    result = reader.readtext(img, detail=0)
    numbers = "".join(result)
    return numbers
