import qrcode
import time
import os

while True:

    # Unique class session code
    session_code = f"CLASS_{int(time.time())}"

    # Delete old QR if exists
    if os.path.exists("attendance_qr.png"):
        os.remove("attendance_qr.png")

    # Create new QR
    img = qrcode.make(session_code)

    # Save in same file
    img.save("attendance_qr.png")

    print("QR generated:", session_code)

    # Refresh every 5 seconds
    time.sleep(5)