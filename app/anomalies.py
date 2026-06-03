from fastapi import APIRouter
import json
import os

router = APIRouter()

@router.get("/stores/{store_id}/anomalies")
def get_anomalies(store_id: str):

    visitors = set()

    if os.path.exists("events.jsonl"):

        with open("events.jsonl", "r") as f:

            for line in f:

                event = json.loads(line)

                visitors.add(event["visitor_id"])

    total_visitors = len(visitors)

    anomalies = []

    # Rule 1
    if total_visitors > 10:

        anomalies.append({
            "type": "HIGH_TRAFFIC",
            "severity": "MEDIUM",
            "message": "Unusual visitor traffic detected"
        })

    # Rule 2
    if total_visitors < 2:

        anomalies.append({
            "type": "LOW_TRAFFIC",
            "severity": "LOW",
            "message": "Store traffic below normal"
        })

    # Rule 3
    if total_visitors > 20:

        anomalies.append({
            "type": "QUEUE_BUILDUP",
            "severity": "HIGH",
            "message": "Possible billing queue buildup"
        })

    return {
        "store_id": store_id,
        "visitor_count": total_visitors,
        "anomalies": anomalies
    }