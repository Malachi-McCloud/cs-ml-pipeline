import cv2

# Force macOS to use the AVFoundation backend
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

if not cap.isOpened():
    print("Camera failed to open")
else:
    print("Camera opened successfully")
