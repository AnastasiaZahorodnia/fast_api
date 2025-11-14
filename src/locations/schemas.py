from pydantic import BaseModel, Field
from typing import Optional

class CoordsIn(BaseModel):
    lat: float = Field(..., ge=-90, le=90)
    lon: float = Field(..., ge=-180, le=180)

class LocationOut(BaseModel):
    country: str
    city: Optional[str] = None
    region: Optional[str] = None
