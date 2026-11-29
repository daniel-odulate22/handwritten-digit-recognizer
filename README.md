# Handwritten Digit Recognizer

A machine learning-powered web application that recognises handwritten digits (0–9) using a CNN trained on the MNIST dataset.

<img src= "https://github.com/daniel-odulate22/handwritten-digit-recognizer/blob/main/example.png"/>

## Technologies

- Python, TensorFlow / Keras, NumPy, Pillow
- Flask and Flask-CORS
- HTML, CSS, JavaScript

## Project structure

- `backend/`: Flask API and image preprocessing
- `frontend/`: browser interface
- `model/`: trained Keras model
- `training/`: model training code
- `docs/`: API documentation

## Run locally

Use Python 3.10 or 3.11 for a compatible TensorFlow environment.

1. Create and activate a virtual environment from the repository root:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS / Linux:

   ```bash
   source .venv/bin/activate
   ```

2. Install backend dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```

3. Start the API from the repository root:

   ```bash
   python backend/app.py
   ```

   The API runs at `http://127.0.0.1:5000`.

4. Open `frontend/index.html` in a browser. The frontend should send a JSON request to `http://127.0.0.1:5000/predict` with the canvas PNG data URL in the `image` field.

Check `GET /health` to confirm that the API started and loaded the model.

## Prediction API

See [docs/API_CONTRACT.md](docs/API_CONTRACT.md) for request and response formats.
