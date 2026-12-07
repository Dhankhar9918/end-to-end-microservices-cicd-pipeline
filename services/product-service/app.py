from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"service": "Product Service"})

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/products")
def products():
    return jsonify({
        "products": ["Laptop", "Mobile", "Headphones"]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)