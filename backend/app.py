
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def predict():
    # TODO: Receive image and make prediction
    return jsonify({
        "predicted_digit": 7,
        "confidence": 0.98,
        "probabilities": [0.01] * 10
    })

if __name__ == "__main__":
    app.run(debug=True)
