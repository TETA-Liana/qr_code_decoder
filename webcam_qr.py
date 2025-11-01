# file: webcam_qr.py
import cv2

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

print("Press 'q' to quit.")
while True:
  ok, frame = cap.read()
  if not ok:
    break
  data, points, _ = detector.detectAndDecode(frame)
  if data:
    print("QR:", data)
    # Draw polygon if points found
    if points is not None:
      pts = points.astype(int).reshape(-1, 2)
      for i in range(len(pts)):
        cv2.line(frame, tuple(pts[i]), tuple(pts[(i+1) % len(pts)]), (0, 255, 0), 2)
  cv2.imshow("QR Scanner", frame)
  if cv2.waitKey(1) & 0xFF == ord('q'):
    break

cap.release()
cv2.destroyAllWindows()