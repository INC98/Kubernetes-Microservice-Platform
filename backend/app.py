from flask import Flask
import socket

app = Flask(__name__)


@app.route("/api/status")
def status():
    return {
        "application": "demo-api",
        "environment": "dev",
        "status": "running",
        "hostname": socket.gethostname()
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)