from fastapi import APIRouter
from app.models import Event
from app.database import conn

router = APIRouter()
@router.post("/events/ingest")
def ingest(event: Event):

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO events
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            event.event_id,
            getattr(event, "camera_id", ""),
            event.visitor_id,
            event.event_type,
            event.timestamp
        )
    )

    conn.commit()

    return {
        "message": "Event stored"
    }