import cv2
import oracledb
from datetime import datetime

# Oracle connection
oracledb.init_oracle_client(
    lib_dir=r"C:\oracle\instantclient_23_0"
)

connection = oracledb.connect(
    user="scott",
    password="tiger",
    host="127.0.0.1",
    port=1521,
    service_name="orcldee"
)
cursor = connection.cursor()

# QR scanner
detector = cv2.QRCodeDetector()
camera = cv2.VideoCapture(0)

student_id = 1003   # Example student

while True:
    success, frame = camera.read()

    data, bbox, _ = detector.detectAndDecode(frame)

    if data:
        print("Scanned:", data)

        # Save attendance
        cursor.execute("""
            INSERT INTO attendance
            VALUES (:1, :2, :3, :4, :5)
        """, (
            1,
            student_id,
            "Python",
            datetime.now(),
            "Present"
        ))

        connection.commit()

        print("Attendance marked successfully!")
        break

    cv2.imshow("Scanner", frame)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()