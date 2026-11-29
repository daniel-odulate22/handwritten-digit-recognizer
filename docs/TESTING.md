# Testing and Documentation

## Overview

Testing focused on verifying the handwritten digit recognizer's frontend, backend API, image preprocessing and error handling.

## API

### GET /health

Returns the status of the Flask server and confirms whether the trained model is loaded.

### POST /predict

Accepts a Base64-encoded image and returns:

- Predicted digit
- Prediction confidence
- Probability values for digits 0–9

## Frontend Testing

The frontend was checked for:

- Digit drawing
- Canvas clearing
- Blank-canvas validation
- Mock prediction
- Prediction display
- Confidence display
- Probability bars
- Error messages
- Backend API communication

## Known Issue

Local backend setup encountered a Python dependency installation issue involving Pillow. This prevented complete local TensorFlow integration testing.

## Conclusion

The implemented frontend and backend components follow the documented API contract and provide the required functionality for the handwritten digit recognition system.
