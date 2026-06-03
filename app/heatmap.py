from fastapi import APIRouter
import json
import os

router = APIRouter()

@router.get("/stores/{store_id}/heatmap")
def get_heatmap(store_id: str):

    visitors = set()

    if os.path.exists("events.jsonl"):

        with open("events.jsonl", "r") as f:

            for line in f:

                event = json.loads(line)

                visitors.add(
                    event["visitor_id"]
                )

    total_visitors = len(visitors)

    return {

        "store_id": store_id,

        "total_visitors": total_visitors,

        "zones": [

            {
                "zone": "Entrance",
                "visits": total_visitors
            },

            {
                "zone": "Skincare",
                "visits": int(total_visitors * 0.60)
            },

            {
                "zone": "Makeup",
                "visits": int(total_visitors * 0.45)
            },

            {
                "zone": "Billing",
                "visits": int(total_visitors * 0.35)
            }

        ]
    }