# Section B - Task 4: Live Delivery Agent Face Verifier
# It detects that a face is present. It does not check whose face it is.

import os
import sys

import cv2

FOLDER = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT_PATH = os.path.join(FOLDER, "agent_snapshot.jpg")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Error: could not open the webcam.")
    sys.exit(1)

print("Press 's' to save a snapshot and 'q' to quit.")

while True:
    success, frame = camera.read()
    if not success:
        print("Error: could not read from the webcam.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=6, minSize=(80, 80)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Agent Detected", (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Delivery Agent Verifier", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        if cv2.imwrite(SNAPSHOT_PATH, frame):
            print("Snapshot saved as agent_snapshot.jpg")
    elif key == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
