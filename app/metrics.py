from fastapi import APIRouter
import json
import os

router = APIRouter()

@router.get("/stores/{store_id}/metrics")
def get_metrics(store_id: str):

    visitors = set()

    # Initialize all cameras
    camera_counts = {
        "CAM 1": 0,
        "CAM 2": 0,
        "CAM 3": 0,
        "CAM 4": 0,
        "CAM 5": 0
    }

    purchases = 0
    revenue = 0

    # Read CCTV Events
    if os.path.exists("events.jsonl"):

        with open("events.jsonl", "r") as f:

            for line in f:

                event = json.loads(line)

                visitor_id = event["visitor_id"]
                camera_id = event["camera_id"]

                visitors.add(visitor_id)

                if camera_id in camera_counts:
                    camera_counts[camera_id] += 1

    # Read Purchase Events
    if os.path.exists("purchase_events.jsonl"):

        with open("purchase_events.jsonl", "r") as f:

            for line in f:

                event = json.loads(line)

                purchases += 1

                revenue += float(
                    event.get("amount", 0)
                )

    unique_visitors = len(visitors)

    conversion_rate = 0

    if unique_visitors > 0:

        conversion_rate = round(
            (purchases / unique_visitors) * 100,
            2
        )

    avg_basket_size = 0

    if purchases > 0:

        avg_basket_size = round(
            revenue / purchases,
            2
        )

    return {

        "store_id": store_id,

        "total_visitors": unique_visitors,

        "camera_wise_visitors": camera_counts,

        "purchases": purchases,

        "revenue": round(revenue, 2),

        "avg_basket_size": avg_basket_size,

        "conversion_rate": conversion_rate
    }