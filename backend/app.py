
import pytesseract


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

from flask import Flask, request
import cv2
import numpy as np
import pytesseract

app = Flask(__name__)

@app.route('/')
def home():
    return "VisionScan AI Backend Running"

@app.route('/scan', methods=['POST'])
def scan():
    file = request.files['image']
    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
    text = pytesseract.image_to_string(img)
    return f"Detected Text: {text}"

if __name__ == "__main__":
    app.run(debug=True)
