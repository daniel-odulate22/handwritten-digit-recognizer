# Handwritten Digit Recognizer

A machine learning-powered web application that recognises handwritten digits (0–9) using a convolutional neural network (CNN) trained on the MNIST dataset.

![Handwritten Digit Recognizer example](example.png)

## Technologies

- **Machine learning:** Python, TensorFlow / Keras, NumPy, Pillow
- **Backend:** Flask, Flask-CORS
- **Frontend:** HTML, CSS, JavaScript

## Project structure

```text
handwritten-digit-recognizer/
├── backend/
│   ├── app.py
│   ├── preprocessing.py
│   └── requirements.txt
├── docs/
│   ├── API_CONTRACT.md
│   └── TESTING.md
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── model/
│   └── handwritten_digit_model.keras
├── tests/
│   └── TEST_REPORT.md
├── training/
│   └── train.py
├── example.png
├── README.md
└── .gitignore
```

**Implementation notes:**
- The current frontend's HTML, CSS, and JavaScript are contained in `frontend/index.html`. The separate `script.js` and `style.css` files are placeholders.
- Image preprocessing is currently implemented inside `backend/app.py`. The separate `backend/preprocessing.py` file is a placeholder.
- The model was trained in Google Colab and exported to `model/handwritten_digit_model.keras`. The `training/train.py` file is a placeholder; it is not the script used to produce the submitted model.
- `tests/TEST_REPORT.md` contains the manual testing report. It is not an automated test suite.

## Model training and performance

The CNN was trained using the MNIST handwritten digit dataset in Google Colab.

- Training samples: 60,000
- Test samples: 10,000
- Training epochs: 5
- Test accuracy: **99.04%**
- Test loss: **0.0252**

The reported accuracy and loss are measured on the MNIST test dataset. Results on arbitrary drawings may differ because users' handwriting and drawing styles can vary.

## Requirements

The project was tested with:

- Python 3.12
- TensorFlow 2.21.0
- pip
- A modern web browser

Other dependency versions may require compatibility adjustments.

## Run locally

Run the following commands from the repository root.

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

2. Activate it.

   **Windows PowerShell:**

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   source .venv/bin/activate
   ```

3. Install the backend dependencies:

   ```bash
   pip install -r backend/requirements.txt
   ```

4. Start the Flask API:

   ```bash
   python backend/app.py
   ```

   The API runs locally at `http://127.0.0.1:5000`.

5. Open `frontend/index.html` in a browser. The frontend sends the canvas image to `http://127.0.0.1:5000/predict`.

6. Check that the backend and model have loaded by visiting:

   ```text
   http://127.0.0.1:5000/health
   ```

   A successful response contains `"status": "ok"` and `"model_loaded": true`.

**Note:** The frontend is configured for local development and expects the Flask API at `127.0.0.1:5000`. This is not a public deployment URL.

## Prediction API

The backend exposes:
- `GET /health` — checks API and model status.
- `POST /predict` — accepts a base64-encoded image and returns the predicted digit, confidence, and class probabilities.

See [docs/API_CONTRACT.md](docs/API_CONTRACT.md) for request and response examples.

## Limitations

- The application is configured for local execution; it is not deployed to a public hosting service.
- The model is evaluated on MNIST, so performance may vary on handwriting that differs from the dataset.
- The frontend's CSS and JavaScript and the backend preprocessing logic are currently kept in their respective main files rather than separated into modules.
