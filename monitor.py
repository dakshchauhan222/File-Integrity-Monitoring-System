import os
import hashlib
import hmac
import sqlite3
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

# -----------------------------
# Step 1: Configuration
# -----------------------------
MONITOR_FOLDER = "monitor_folder"
DB_FILE = "database.db"
LOG_FILE = "logs.txt"
SECRET_KEY = b"my_super_secret_key"  

# -----------------------------
# Step 2: Helper functions
# -----------------------------
def compute_sha256(file_path):
    """Compute SHA-256 hash of a file"""
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(4 * 1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()

def compute_hmac(file_sha256):
    """Compute HMAC using secret key and SHA-256"""
    return hmac.new(SECRET_KEY, file_sha256.encode(), hashlib.sha256).hexdigest()

def log_event(message):
    """Append event message to log file"""
    print(message)
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")

# -----------------------------
# Step 3: Initialize baseline
# -----------------------------
def initialize_baseline():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            path TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL,
            hmac TEXT NOT NULL
        )
        """)
        for root, dirs, files in os.walk(MONITOR_FOLDER):
            for file in files:
                path = os.path.join(root, file)
                sha = compute_sha256(path)
                hmac_value = compute_hmac(sha)
                cursor.execute("INSERT OR REPLACE INTO files (path, sha256, hmac) VALUES (?, ?, ?)",
                               (path, sha, hmac_value))
        conn.commit()
    log_event("Baseline initialized. Monitoring for changes...")

# -----------------------------
# Step 4: Event handler
# -----------------------------
class MyHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
        path = event.src_path
        sha_new = compute_sha256(path)
        hmac_new = compute_hmac(sha_new)
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT sha256, hmac FROM files WHERE path = ?", (path,))
            row = cursor.fetchone()
            if row:
                stored_hmac = row[1]
                if stored_hmac != hmac_new:
                    log_event(f"[TAMPER DETECTED] {path}")
                    cursor.execute("UPDATE files SET sha256 = ?, hmac = ? WHERE path = ?",
                                   (sha_new, hmac_new, path))
                    conn.commit()
            else:
                log_event(f"[NEW FILE] {path}")
                cursor.execute("INSERT INTO files (path, sha256, hmac) VALUES (?, ?, ?)",
                               (path, sha_new, hmac_new))
                conn.commit()

    def on_created(self, event):
        if event.is_directory:
            return
        path = event.src_path
        sha_new = compute_sha256(path)
        hmac_new = compute_hmac(sha_new)
        log_event(f"[NEW FILE] {path}")
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT OR REPLACE INTO files (path, sha256, hmac) VALUES (?, ?, ?)",
                           (path, sha_new, hmac_new))
            conn.commit()

    def on_deleted(self, event):
        if event.is_directory:
            return
        path = event.src_path
        log_event(f"[DELETED] {path}")
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM files WHERE path = ?", (path,))
            conn.commit()

# -----------------------------
# Step 5: Start monitoring
# -----------------------------
if __name__ == "__main__":
    initialize_baseline()

    event_handler = MyHandler()
    observer = Observer()
    observer.schedule(event_handler, MONITOR_FOLDER, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
