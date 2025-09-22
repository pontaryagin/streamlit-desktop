import os
import subprocess
import sys
import threading
import time

import webview
import urllib.request

def start_streamlit():
    cmd = [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501", "--server.headless", "true"]
    subprocess.Popen(cmd, cwd=os.path.dirname(__file__))


def wait_for_server(timeout=15):
    url = "http://127.0.0.1:8501"
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=1):
                return True
        except Exception:
            time.sleep(0.5)
    return False


def open_window():
    started = wait_for_server()
    if not started:
        print("Streamlit server did not start within timeout. Open http://localhost:8501 manually.")
    webview.create_window("Streamlit Desktop", "http://127.0.0.1:8501", width=1000, height=800, text_select=True)
    webview.start()


if __name__ == '__main__':
    t = threading.Thread(target=start_streamlit, daemon=True)
    t.start()
    open_window()
