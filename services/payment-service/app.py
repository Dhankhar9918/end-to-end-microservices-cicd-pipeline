from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "Payment Service"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/payment")
def payment():
    return jsonify({"message": "Payment processed successfully"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)