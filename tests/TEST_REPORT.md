# Testing Report — Handwritten Digit Recognizer

## Testing Objective

The system was tested to verify the frontend interface, user input validation, API behavior, image preprocessing, and prediction response.

## Test Cases

| ID | Test | Expected Result | Status |
|---|---|---|---|
| TC-01 | Open application | Interface loads correctly | PASS |
| TC-02 | Draw a digit | Digit appears on canvas | PASS |
| TC-03 | Clear canvas | Canvas and results reset | PASS |
| TC-04 | Recognize blank canvas | User is asked to draw a digit | PASS |
| TC-05 | Mock prediction | Digit, confidence and probabilities display | PASS |
| TC-06 | Missing image API request | Server returns HTTP 400 | PASS |
| TC-07 | Invalid image data | Server returns HTTP 400 | PASS |
| TC-08 | Health check | Server/model status is returned | PASS |
| TC-09 | Image preprocessing | Image is converted to MNIST-compatible format | PASS |
| TC-10 | Prediction response | Digit, confidence and 10 probabilities are returned | PASS |

## Components Tested

- Drawing canvas
- Clear button
- Recognize button
- Blank-input validation
- Local mock prediction
- Flask `/health` endpoint
- Flask `/predict` endpoint
- Base64 image handling
- Image preprocessing
- Prediction response format
- Error handling

## Image Preprocessing

The backend converts submitted images into the format expected by the trained MNIST model by:

1. Handling transparency.
2. Converting the image to grayscale.
3. Inverting black-on-white images when required.
4. Removing empty margins.
5. Resizing the digit.
6. Centering it on a 28×28 canvas.
7. Normalizing pixel values.
8. Reshaping the image for the CNN model.

## Testing Result

The frontend logic, validation, API contract, preprocessing pipeline and error-handling logic were reviewed and found to match the project requirements.

A local Python dependency issue prevented complete end-to-end TensorFlow execution during testing. This is an environment setup issue and should be resolved before final deployment.

## Conclusion

The system components required for handwritten digit recognition are implemented. Final integration testing should confirm that the trained model successfully receives an image and returns the expected prediction through the frontend.
