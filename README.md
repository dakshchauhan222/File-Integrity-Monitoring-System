# 🛡️ HashGard FIM (File Integrity Monitor)

HashGard FIM is a real-time file integrity monitoring system designed to detect and alert you to any unauthorized modifications, creations, or deletions within a specified directory. Using SHA-256 hashing and HMAC (Hash-based Message Authentication Code), it ensures that your files haven't been tampered with.

## ✨ Features

- **Real-time Monitoring**: Uses the `watchdog` library to detect file system changes instantly.
- **Tamper Detection**: Employs HMAC with a secret key to verify that changes are authorized.
- **Web Dashboard**: A sleek Flask-based web interface to view logs and the current state of monitored files.
- **Persistence**: File states and hashes are stored in a SQLite database for consistency across restarts.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Monitoring**: Watchdog
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.x installed.

### 2. Install Dependencies
Install the required Python packages:

```bash
pip install flask watchdog
```

### 3. Project Structure
```text
HASHGARD FIM/
├── monitor_folder/     # Put files you want to monitor here
├── web/                # Frontend dashboard files
│   ├── index.html
│   ├── style.css
│   └── script.js
├── monitor.py          # Real-time monitoring logic
├── server.py           # Flask web server
├── database.db         # (Generated) SQLite database
└── logs.txt            # (Generated) Activity logs
```

### 4. Running the Project

1. **Start Monitoring**: Run the monitor script to begin tracking changes in the `monitor_folder`.
   ```bash
   python monitor.py
   ```

2. **Launch Dashboard**: In a separate terminal, start the web server to view the results.
   ```bash
   python server.py
   ```
   Open your browser and navigate to `http://localhost:5000`.

## 🔒 Security
The project uses an HMAC secret key defined in `monitor.py`. In a production environment, this key should be managed securely (e.g., via environment variables).

## 📝 License
This project is open-source. Feel free to contribute!
