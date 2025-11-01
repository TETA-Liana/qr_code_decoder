# file: decode_qr_pyzbar.py
import sys
from PIL import Image
from pyzbar.pyzbar import decode, ZBarSymbol

def decode_qr(path: str):
  try:
    img = Image.open(path)
  except Exception as e:
    print(f"Could not open image: {e}")
    sys.exit(1)

  results = decode(img, symbols=[ZBarSymbol.QRCODE])
  if not results:
    print("No QR code detected.")
    return

  for i, r in enumerate(results, 1):
    # r.data is bytes; decode to UTF-8 safely
    try:
      text = r.data.decode("utf-8")
    except UnicodeDecodeError:
      text = r.data.decode("latin-1", errors="replace")
    print(f"[{i}] {text}")

if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Usage: python decode_qr_pyzbar.py <image_path>")
    sys.exit(1)
  decode_qr(sys.argv[1])