from flask import Flask
from recognize import recognize_face  # Updated recognize_face returns (success, message)
import os
import csv

app = Flask(__name__)

@app.route("/")
def home():
    return "Face Attendance System Running<br><br>" \
           "<a href='/punch_in'>Punch In</a><br>" \
           "<a href='/punch_out'>Punch Out</a><br>" \
           "<a href='/attendance'>View Attendance</a>"

@app.route("/punch_in")
def punch_in():
    success, message = recognize_face("Punch-In")
    return f"<h3>{message}</h3><br><a href='/'>Go back</a>"

@app.route("/punch_out")
def punch_out():
    success, message = recognize_face("Punch-Out")
    return f"<h3>{message}</h3><br><a href='/'>Go back</a>"

@app.route("/attendance")
def attendance():
    # Show attendance.csv content as simple HTML table
    if not os.path.exists("attendance.csv"):
        return "<h3>No attendance records found.</h3><br><a href='/'>Go back</a>"

    with open("attendance.csv", "r") as f:
        lines = f.readlines()

    table_html = "<h3>Attendance Log</h3><table border='1' cellpadding='5'><tr><th>User ID</th><th>Status</th><th>Timestamp</th></tr>"
    for line in lines:
        user_id, status, timestamp = line.strip().split(",")
        table_html += f"<tr><td>{user_id}</td><td>{status}</td><td>{timestamp}</td></tr>"
    table_html += "</table><br><a href='/'>Go back</a>"

    return table_html

if __name__ == "__main__":
    app.run(debug=True)
