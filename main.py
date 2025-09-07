
import cv2
from ocr_utils import extract_text, extract_license_details
from qr_utils import extract_qr_data
from db_utils import validate_license
from datetime import datetime

def check_expiry(expiry_str):
    try:
        expiry_date = datetime.strptime(expiry_str, "%d/%m/%Y")
        today = datetime.now()
        if expiry_date >= today:
            print("✅ License is NOT expired.")
            return True
        else:
            print("❌ License is EXPIRED.")
            return False
    except Exception as e:
        print("❌ Invalid date format:", e)
        return False

def capture_license():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    if ret:
        cv2.imwrite("captured.jpg", frame)
        print("[✔] License captured.")
    cam.release()

def main():
    capture_license()

    print("\n--- OCR Extraction ---")
    text = extract_text("captured.jpg")
    print(text)

    details = extract_license_details(text)
    if details['license_no']:
        print("License Details (OCR):", details)
        result = validate_license(details['license_no'])
        if result:
            print("✅ License Found in Database:", result)
            check_expiry(details['expiry'])
        else:
            print("❌ License Not Found. Trying QR fallback...")
    else:
        print("❌ OCR Failed. Trying QR fallback...")

    # QR Fallback
    qr_data = extract_qr_data("captured.jpg")
    if qr_data:
        print("QR Code Data:", qr_data)
    else:
        print("No QR Code detected.")

if __name__ == "__main__":
    main()
