from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "Order Service"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/order")
def order():
    return jsonify({"message": "Order created successfully"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)