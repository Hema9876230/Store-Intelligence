from pydantic import BaseModel

class Event(BaseModel):
    event_id: str
    camera_id: str
    visitor_id: str
    event_type: str
    timestamp: str