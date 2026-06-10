from openpyxl import Workbook
from flask import Flask, render_template, request, send_file, session
import qrcode
import time

app = Flask(__name__)

app.secret_key = "attendance123"

# Store present students
present_students = []

# Teacher data
teachers = {

    "bhagyesh": {
        "password": "1234",
        "subject": "Python"
    },

    "ravi": {
        "password": "5678",
        "subject": "Java"
    },

    "priya": {
        "password": "9999",
        "subject": "AI"
    }

}


# Teacher Login
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        username = request.form["username"].lower()
        password = request.form["password"]

        if username in teachers:

            if password == teachers[username]["password"]:

                return render_template(
                    "teacher_dashboard.html",
                    teacher_name=username.title() + " Sir",
                    subject=teachers[username]["subject"],
                    total_classes=1
                )

        return "Invalid Login"

    return render_template("teacher_login.html")


# Student Login
@app.route("/student", methods=["GET", "POST"])
def student():

    if request.method == "POST":

        student_name = request.form.get("student_name")
        student_id = request.form.get("student_id")

        session["student_name"] = student_name
        session["student_id"] = student_id

        return render_template(
            "student_scanner.html",
            student_name=student_name,
            student_id=student_id
        )

    return render_template("student_login.html")


# QR Generate
@app.route("/generate_qr")
def generate_qr():

    current_time = int(time.time())

    qr_link = f"http://192.168.137.123:5000/mark_attendance?session={current_time}"
    img = qrcode.make(qr_link)

    # Always overwrite same file
    img.save("attendance_qr.png")

    print("QR Generated:", qr_link)

    return send_file(
        "attendance_qr.png",
        mimetype="image/png",
        max_age=0
    )
# Attendance
@app.route("/mark_attendance")
def mark_attendance():

    if "student_id" not in session:

        return """
        <h1>❌ Access Denied</h1>
        <h2>Please login first</h2>
        """

    student_name = session.get("student_name", "Unknown")
    student_id = session.get("student_id", "Unknown")
    
    student_data = (student_name, student_id)

    if student_data not in present_students:
         
         present_students.append(student_data)

    total_classes = 1
    present_classes = 1
    absent_classes = 0

    attendance_percent = 100

    return f"""
    <h1>✅ Attendance Marked Successfully</h1>

    <h2>Student ID: {student_id}</h2>

    <h2>Total Classes: {total_classes}</h2>

    <h2>Present Classes: {present_classes}</h2>

    <h2>Absent Classes: {absent_classes}</h2>

    <h2>Attendance: {attendance_percent}%</h2>

    <h2>🌟 Excellent! Keep it up</h2>
    """


# Show Present Students
@app.route("/present_students")
def show_present_students():

    total_present = len(present_students)

    student_list = ""

    for student in present_students:
        student_list += f"<li>{student}</li>"

    return f"""
    <h1>📋 Present Students</h1>

    <h2>Total Present: {total_present}</h2>

    <ul>
        {student_list}
    </ul>
    """


# Download Excel
@app.route("/download_excel")
def download_excel():

    wb = Workbook()
    ws = wb.active

    ws.title = "Attendance"

    ws.append(["Student Name", "Student ID"])

    for student in present_students:
        ws.append(list(student))

    file_name = "attendance.xlsx"
    wb.save(file_name)

    return send_file(
        file_name,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)