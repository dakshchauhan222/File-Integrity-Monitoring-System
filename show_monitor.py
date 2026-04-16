import sqlite3
import os

DB_FILE = "database.db"
LOG_FILE = "logs.txt"

# --------- Read monitored files ---------
if os.path.exists(DB_FILE):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT path, sha256, hmac FROM files")
    rows = cur.fetchall()
    conn.close()

    print("=== Monitored Files ===")
    if rows:
        for r in rows:
            print(f"Path: {r[0]}")
            print(f"SHA-256: {r[1]}")
            print(f"HMAC: {r[2]}")
            print("-" * 40)
    else:
        print("No files monitored yet.")
else:
    print("Database not found. Run monitor.py first.")

# --------- Read recent logs ---------
if os.path.exists(LOG_FILE):
    print("\n=== Recent Logs ===")
    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
        if lines:
            for line in lines[-20:]:  # last 20 lines
                print(line.strip())
        else:
            print("No logs yet.")
else:
    print("Log file not found. Run monitor.py first.")
