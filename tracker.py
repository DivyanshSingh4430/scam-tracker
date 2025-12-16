print("Tracker file started")

from flask import Flask, request, redirect
import requests
import sqlite3
import datetime

app = Flask(__name__)
DB_NAME = "scam_logs.db"

# Initialize database
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ip TEXT,
            city TEXT,
            region TEXT,
            country TEXT,
            isp TEXT,
            device TEXT,
            browser TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def track():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)

    try:
        geo = requests.get(f"http://ip-api.com/json/{ip}", timeout=5).json()
    except:
        geo = {}

    data = (
        datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ip,
        geo.get("city", "Unknown"),
        geo.get("regionName", "Unknown"),
        geo.get("country", "Unknown"),
        geo.get("isp", "Unknown"),
        request.user_agent.platform or "Unknown",
        request.user_agent.browser or "Unknown"
    )

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        INSERT INTO logs (timestamp, ip, city, region, country, isp, device, browser)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()

    return redirect("https://www.google.com")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)