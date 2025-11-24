from pydantic import BaseModel
from typing import Optional, List

class LifeEvent(BaseModel):
    life_id: Optional[int] = None
    title: str
    date: Optional[str] = None
    time: Optional[str] = None
    time_till: Optional[str] = None
    color: int

class Event(BaseModel):
    event_id: Optional[int] = None
    title: str
    time: Optional[str] = None
    location: Optional[str] = None

class Artist(BaseModel):
    artist_id: Optional[int] = None
    name: str
    # If you want to include events in the response:
    events: Optional[List[Event]] = None