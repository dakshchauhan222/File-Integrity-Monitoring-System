from flask import Flask, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__, static_folder="web", static_url_path="")

DB_FILE = "database.db"
LOG_FILE = "logs.txt"

@app.route("/")
def index():
    return send_from_directory("web", "index.html")

@app.route("/api/logs")
def get_logs():
    if not os.path.exists(LOG_FILE):
        return jsonify([])
    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
    return jsonify(lines[-100:])

@app.route("/api/files")
def get_files():
    if not os.path.exists(DB_FILE):
        return jsonify([])
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT path, sha256, hmac FROM files")
    rows = cur.fetchall()
    conn.close()
    files = [{"path": r[0], "sha256": r[1], "hmac": r[2]} for r in rows]
    return jsonify(files)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
