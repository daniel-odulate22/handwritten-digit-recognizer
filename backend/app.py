import base64
import binascii
from io import BytesIO
from pathlib import Path

import numpy as np
from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from PIL import Image, ImageOps
from tensorflow.keras.models import load_model


app = Flask(__name__)
CORS(app)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "model" / "handwritten_digit_model.keras"
FRONTEND_PATH = PROJECT_ROOT / "frontend" / "index.html"

# Load the trained model once per serverless instance, not on every request.
model = load_model(MODEL_PATH, compile=False)


@app.route("/", methods=["GET"])
def home():
    """Serve the web interface from the same origin as the prediction API."""
    return send_file(FRONTEND_PATH)


def preprocess_image(image_bytes):
    """Convert a drawing into the 28x28 format used by the MNIST model."""
    with Image.open(BytesIO(image_bytes)) as source:
        image = source.convert("RGBA")

    # Canvas PNGs can have a transparent background. Composite transparency
    # onto black so the white drawing matches MNIST's white-on-black format.
    background = Image.new("RGBA", image.size, (0, 0, 0, 255))
    image = Image.alpha_composite(background, image).convert("L")

    # Also support opaque black-on-white images.
    if np.asarray(image, dtype=np.uint8).mean() > 127:
        image = ImageOps.invert(image)

    # Remove empty margins, then fit the digit inside a 20x20 area.
    image = image.point(lambda pixel: 255 if pixel > 30 else 0)
    bounding_box = image.getbbox()
    if bounding_box is None:
        raise ValueError("The image does not contain a visible digit.")

    digit = image.crop(bounding_box)
    digit.thumbnail((20, 20), Image.Resampling.LANCZOS)

    # Center the resized digit on a 28x28 black canvas, similar to MNIST.
    canvas = Image.new("L", (28, 28), 0)
    x_offset = (28 - digit.width) // 2
    y_offset = (28 - digit.height) // 2
    canvas.paste(digit, (x_offset, y_offset))

    array = np.asarray(canvas, dtype=np.float32) / 255.0
    return array.reshape(1, 28, 28, 1)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(silent=True) or {}
    image_data = payload.get("image")

    if not image_data:
        return jsonify({"error": "No image provided. Send a base64 image in the 'image' field."}), 400

    # Accept either a raw base64 string or a data URL from canvas.toDataURL().
    if isinstance(image_data, str) and image_data.startswith("data:"):
        try:
            image_data = image_data.split(",", 1)[1]
        except IndexError:
            return jsonify({"error": "Invalid image data URL."}), 400

    try:
        image_bytes = base64.b64decode(image_data, validate=True)
        model_input = preprocess_image(image_bytes)
        probabilities = model.predict(model_input, verbose=0)[0]
    except (binascii.Error, ValueError) as error:
        return jsonify({"error": str(error) or "Invalid image data."}), 400
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction failed. Check the server logs."}), 500

    predicted_digit = int(np.argmax(probabilities))
    confidence = float(probabilities[predicted_digit])

    return jsonify({
        "predicted_digit": predicted_digit,
        "confidence": confidence,
        "probabilities": [float(value) for value in probabilities]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
