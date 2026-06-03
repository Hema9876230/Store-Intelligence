import cv2
from ultralytics import YOLO

print("Starting Detection...")

model = YOLO("yolov8n.pt")

VIDEO_PATH = r"CCTV Footage/CAM 1.mp4"

cap = cv2.VideoCapture(VIDEO_PATH)

print("Video opened:", cap.isOpened())

frame_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Video Finished")
        break

    frame_count += 1

    results = model(frame, verbose=False)[0]

    person_count = 0

    for box in results.boxes:
        cls = int(box.cls[0])

        if cls == 0:
            person_count += 1

    if frame_count % 30 == 0:
        print(
            f"Frame {frame_count} | Persons Detected: {person_count}"
        )

cap.release()

print("Detection Completed")