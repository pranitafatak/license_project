
from pyzbar.pyzbar import decode
from PIL import Image

def extract_qr_data(image_path):
    decoded = decode(Image.open(image_path))
    if decoded:
        return decoded[0].data.decode()
    return None
