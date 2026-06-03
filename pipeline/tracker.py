import cv2
import supervision as sv
from ultralytics import YOLO
import json
import uuid
import os
from datetime import datetime

print("===== STORE INTELLIGENCE TRACKER =====")

# Load YOLO Model
model = YOLO("yolov8n.pt")

# CCTV Folder
VIDEO_FOLDER = "CCTV Footage"

# Output File
EVENTS_FILE = "events.jsonl"

# Clear old file
with open(EVENTS_FILE, "w") as f:
    pass

total_visitors = 0
total_events = 0


def process_video(video_path, camera_id):

    global total_visitors
    global total_events

    print(f"\nProcessing {camera_id}")

    tracker = sv.ByteTrack()

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Cannot open {video_path}")
        return

    seen_ids = set()
    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Speed Optimization
        if frame_count % 3 != 0:
            continue

        # YOLO Detection
        results = model(frame, verbose=False)[0]

        detections = sv.Detections.from_ultralytics(results)

        # Person Class Only
        if detections.class_id is not None:
            detections = detections[detections.class_id == 0]

        # Tracking
        detections = tracker.update_with_detections(
            detections
        )

        # Generate Events
        if detections.tracker_id is not None:

            for tracker_id in detections.tracker_id:

                unique_id = f"{camera_id}_{tracker_id}"

                if unique_id not in seen_ids:

                    seen_ids.add(unique_id)

                    event = {
                        "event_id": str(uuid.uuid4()),
                        "camera_id": camera_id,
                        "visitor_id": unique_id,
                        "event_type": "ENTRY",
                        "timestamp": datetime.utcnow().isoformat()
                    }

                    with open(EVENTS_FILE, "a") as f:
                        f.write(
                            json.dumps(event)
                            + "\n"
                        )

                    total_events += 1

        if frame_count % 300 == 0:

            print(
                f"{camera_id} | Frame {frame_count} | Visitors: {len(seen_ids)}"
            )

    cap.release()

    total_visitors += len(seen_ids)

    print(
        f"{camera_id} Completed | Unique Visitors: {len(seen_ids)}"
    )


# Process All Videos
for video_file in os.listdir(VIDEO_FOLDER):

    if video_file.endswith(".mp4"):

        video_path = os.path.join(
            VIDEO_FOLDER,
            video_file
        )

        camera_id = video_file.replace(
            ".mp4",
            ""
        )

        process_video(
            video_path,
            camera_id
        )

print("\n========== SUMMARY ==========")
print("Total Visitors:", total_visitors)
print("Total Events:", total_events)
print("Events File:", EVENTS_FILE)
print("=============================")