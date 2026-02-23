from pydantic import BaseModel
from typing import List

class TripDetail(BaseModel):
    place: str
    description: str

class TripRequest(BaseModel):
    destination: str
    duration_days: int = 5

class TripPlan(BaseModel):
    destination: str
    total_amount_usd: float
    places_to_visit: List[TripDetail]
    notes: str
