import time
import os

LOG_DIR = "outputs"
LOG_FILE = os.path.join(LOG_DIR, "logs.txt")

def ensure_log_dir():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)

def log_event(event_type, details=""):
    ensure_log_dir()
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {event_type}: {details}\n")