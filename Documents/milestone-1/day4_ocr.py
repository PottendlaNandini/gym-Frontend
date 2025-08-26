import cv2
import pytesseract
def extract_text(image_path):
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"❌ Could not read file: {image_path}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    return text

sample = r"C:\Users\potte\Documents\milestone-1\data\sample_report.png"
print("Extracted Text:\n", extract_text(sample))

