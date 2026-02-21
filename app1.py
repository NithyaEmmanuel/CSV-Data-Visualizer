import webview
import subprocess
import time
import os
import sys

def main():
    port = 2718

    # Detect base path
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
        python_cmd = "python"   # avoid recursive exe launch
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
        python_cmd = sys.executable

    # Path to your marimo notebook
    notebook_path = os.path.join(base_path, "sales_notebook.py")

    # Start marimo server (NO recursion now)
    subprocess.Popen(
        [
            python_cmd, "-m", "marimo", "run", notebook_path,
            "--port", str(port),
            "--no-token",
            "--headless"
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
    )

    # Wait for server
    time.sleep(4)

    # Open inside desktop window
    url = f"http://127.0.0.1:{port}"
    webview.create_window(
        "CSV Visualizer Dashboard",
        url,
        width=1200,
        height=800
    )
    webview.start()

if __name__ == "__main__":
    main()
