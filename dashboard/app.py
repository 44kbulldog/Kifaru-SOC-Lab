from flask import Flask, render_template, request, jsonify
import sqlite3
import os
from pathlib import Path
from dotenv import load_dotenv

# Application configuration
app = Flask(__name__)

DATABASE = Path(__file__).with_name("kifaru.db")

# Load API key securely from local .env file
load_dotenv(Path(__file__).with_name(".env"))
API_KEY = os.getenv("KIFARU_API_KEY")

# Database initialization
def init_db():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            rule TEXT NOT NULL,
            source_ip TEXT,
            target_ip TEXT,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Dashboard homepage
@app.route("/")
def home():
    connection = sqlite3.connect(DATABASE)

    total_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts"
    ).fetchone()[0]

    http_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-001'"
    ).fetchone()[0]

    ssh_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-002'"
    ).fetchone()[0]

    network_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-003'"
    ).fetchone()[0]

    webattack_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-004'"
    ).fetchone()[0]

    login_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-005'"
    ).fetchone()[0]

    connection_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-006'"
    ).fetchone()[0]

    process_alerts = connection.execute(
        "SELECT COUNT(*) FROM alerts WHERE rule = 'KIFARU-007'"
    ).fetchone()[0]

    alerts = connection.execute("""
        SELECT timestamp, rule, source_ip, target_ip, status
        FROM alerts
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "index.html",
        total_alerts=total_alerts,
        http_alerts=http_alerts,
        ssh_alerts=ssh_alerts,
        network_alerts=network_alerts,
        webattack_alerts=webattack_alerts,
        login_alerts=login_alerts,
        connection_alerts=connection_alerts,
        process_alerts=process_alerts,
        alerts=alerts
    )


# Alert ingestion API
@app.route("/api/alerts", methods=["POST"])
def receive_alert():

    if not API_KEY:
        return jsonify({"error": "API key is not configured"}), 500

    if request.headers.get("Authorization") != f"Bearer {API_KEY}":
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    required_fields = ["timestamp", "rule", "status"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    if data["rule"] not in [
        "KIFARU-001",
        "KIFARU-002",
        "KIFARU-003",
        "KIFARU-004",
        "KIFARU-005",
        "KIFARU-006",
        "KIFARU-007"
    ]:
        return jsonify({"error": "Unknown detection rule"}), 400

    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        INSERT INTO alerts
        (timestamp, rule, source_ip, target_ip, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["timestamp"],
        data["rule"],
        data.get("source_ip"),
        data.get("target_ip"),
        data["status"]
    ))

    connection.commit()
    connection.close()

    return jsonify({"message": "Alert received successfully"}), 201


# Application startup
if __name__ == "__main__":
    init_db()

    app.run(
        host="192.168.56.1",
        port=5000,
        debug=False
    )