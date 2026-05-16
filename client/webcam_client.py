import os
os.environ["QT_QPA_PLATFORM"] = "cocoa"

import cv2
import requests

API_URL = "http://127.0.0.1:8000/predict"
MOVEMENT_THRESHOLD = 5000

cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

ret, prev_frame = cap.read()
prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
prev_gray = cv2.GaussianBlur(prev_gray, (21, 21), 0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # Compute the difference
    diff = cv2.absdiff(prev_gray, gray)
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]

    # Count how many pixels have changed
    movement_score = cv2.countNonZero(thresh)

    # Draw the movement score on the screen
    cv2.putText(frame, f"Movement: {movement_score}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)


    # Send frame to API if movement is detected
    if movement_score > MOVEMENT_THRESHOLD:
        _, buffer = cv2.imencode('.jpg', frame)
        response = requests.post(
            API_URL,
            files={"file": ("frame.jpg", buffer.tobytes(), "image/jpeg")}
        )
        print("API Responses:", response.json())

    cv2.imshow("Movement Detection", frame)

    prev_gray = gray

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

cap.release()
cv2.destoryAllWindows()