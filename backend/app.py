from flask import Flask, jsonify, request, session, redirect, send_from_directory
from flask_cors import CORS
import random
from datetime import datetime

app = Flask(__name__, static_folder="../frontend", static_url_path="")
app.secret_key = "altura_secure_key"
CORS(app, supports_credentials=True)

# ---------------- USERS (Demo)
USERS = {
    "admin": "admin123"
}

# ---------------- DATA STORAGE (in-memory demo)
login_activity = []
alerts = [
    {"id": 1, "level": "Critical", "message": "Public S3 bucket detected"},
    {"id": 2, "level": "Critical", "message": "EC2 security group open to 0.0.0.0"}
]

# ---------------- LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if USERS.get(username) == password:
        session["user"] = username
        login_activity.append({
            "user": username,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        return jsonify({"success": True})

    return jsonify({"success": False}), 401

# ---------------- LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login.html")

# ---------------- DASHBOARD DATA
@app.route("/dashboard_data")
def dashboard_data():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({
        "total_users": len(USERS),
        "active_sessions": 1,
        "security_status": "Risk Detected" if alerts else "Safe",
        "alerts_count": len(alerts),
        "alerts": alerts,
        "notifications": len(alerts),
        "activity": login_activity[-5:]
    })

# ---------------- SERVE FILES
@app.route("/")
def login_page():
    return send_from_directory(app.static_folder, "login.html")

@app.route("/dashboard")
def dashboard_page():
    return send_from_directory(app.static_folder, "dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)
