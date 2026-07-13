from ultralytics import YOLO
import cv2

# Load YOLO Model
model = YOLO("yolov8n.pt")

# Open Laptop Webcam
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Detect Objects
    results = model(frame, verbose=False)

    # Draw Bounding Boxes
    annotated = results[0].plot()

    # Show Live Camera
    cv2.imshow("AI Live Traffic Detection", annotated)

    # Press Q to Exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()