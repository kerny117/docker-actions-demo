from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "message": "Hello from st703 Azure + Docker + GitHub Actions",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "env": os.getenv("FLASK_ENV", "production")
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)