import cv2

# OpenCV QR detector
detector = cv2.QRCodeDetector()

camera = cv2.VideoCapture(0)

while True:

    success, frame = camera.read()

    data, bbox, _ = detector.detectAndDecode(frame)

    if data:

        print("Scanned:", data)
        print("Attendance Marked Successfully!")

        break

    cv2.imshow("QR Scanner", frame)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()