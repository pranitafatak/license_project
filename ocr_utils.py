
import easyocr
import re

reader = easyocr.Reader(['en'])

def extract_text(image_path):
    results = reader.readtext(image_path)
    text = "\n".join([res[1] for res in results])
    return text

def extract_license_details(text):
    license_no = re.search(r'[A-Z]{2}\d{2}\s?\d{4,10}', text)
    name = re.search(r'Name[:\-]?\s*([A-Za-z\s]+)', text)
    dob = re.search(r'\d{2}/\d{2}/\d{4}', text)
    expiry = re.search(r'Expiry.*?(\d{2}/\d{2}/\d{4})', text)

    return {
        'license_no': license_no.group() if license_no else None,
        'name': name.group(1).strip() if name else None,
        'dob': dob.group(0) if dob else None,
        'expiry': expiry.group(1) if expiry else None
    }
