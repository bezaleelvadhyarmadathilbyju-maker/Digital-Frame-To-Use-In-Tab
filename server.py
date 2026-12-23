
from flask import Flask, send_from_directory, make_response
from pathlib import Path

app = Flask(__name__)

# Folder containing server.py and index.html
BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def home():
    response = make_response(
        send_from_directory(BASE_DIR, "index.html")
    )
    response.headers["Cache-Control"] = "no-store"
    return response

@app.route("/<path:filename>")
def serve_files(filename):
    file_path = BASE_DIR / filename

    if not file_path.is_file():
        return "File not found", 404

    response = make_response(
        send_from_directory(BASE_DIR, filename)
    )
    response.headers["Cache-Control"] = "no-store"
    return response

@app.route("/health")
def health():
    return {
        "status": "online",
        "app": "Family Dashboard",
        "port": 414
    }

if __name__ == "__main__":
    print("=" * 45)
    print("       FAMILY DASHBOARD SERVER")
    print("=" * 45)
    print("Local:   http://localhost:414")
    print("Network: http://0.0.0.0:414")
    print("=" * 45)

    app.run(
        host="0.0.0.0",
        port=414,
        debug=False
    )
