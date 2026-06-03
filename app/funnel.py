from fastapi import APIRouter
import json
import os

router = APIRouter()

@router.get("/stores/{store_id}/funnel")
def get_funnel(store_id: str):

    visitors = set()

    # CCTV Visitors
    if os.path.exists("events.jsonl"):

        with open("events.jsonl", "r") as f:

            for line in f:

                event = json.loads(line)

                visitors.add(
                    event["visitor_id"]
                )

    entry = len(visitors)

    # Real Purchases
    purchases = 0

    if os.path.exists("purchase_events.jsonl"):

        with open(
            "purchase_events.jsonl",
            "r"
        ) as f:

            for line in f:
                purchases += 1

    # Estimated funnel stages
    zone_visit = int(entry * 0.85)

    billing_queue = min(
        purchases + 10,
        zone_visit
    )

    purchase = purchases

    drop_off = max(
        entry - purchase,
        0
    )

    conversion_rate = 0

    if entry > 0:

        conversion_rate = round(
            purchase / entry * 100,
            2
        )

    return {

        "store_id": store_id,

        "entry": entry,

        "zone_visit": zone_visit,

        "billing_queue": billing_queue,

        "purchase": purchase,

        "drop_off": drop_off,

        "conversion_rate": conversion_rate
    }