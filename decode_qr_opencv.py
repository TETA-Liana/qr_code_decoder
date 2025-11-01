# file: decode_qr_opencv.py
import sys
import cv2

def decode_qr(path: str):
  img = cv2.imread(path)
  if img is None:
    print(f"Could not read image: {path}")
    sys.exit(1)

  detector = cv2.QRCodeDetector()

  # Try multi-QR first (OpenCV >= 4.5.2 has detectAndDecodeMulti)
  if hasattr(detector, "detectAndDecodeMulti"):
    data_list, points, _ = detector.detectAndDecodeMulti(img)
    found = [d for d in data_list if d]
    if found:
      for i, d in enumerate(found, 1):
        print(f"[{i}] {d}")
      return

  # Fallback to single QR
  data, points, _ = detector.detectAndDecode(img)
  if data:
    print(data)
  else:
    print("No QR code detected.")

if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Usage: python decode_qr_opencv.py <image_path>")
    sys.exit(1)
  decode_qr(sys.argv[1])