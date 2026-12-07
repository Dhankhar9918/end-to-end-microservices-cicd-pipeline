
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "service": "Login Service",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

@app.route("/login")
def login():
    return jsonify({
        "message": "User login successful"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
