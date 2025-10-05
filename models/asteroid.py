# models/asteroids.py
from pydantic import BaseModel
from typing import Optional

class Asteroid(BaseModel):
    name: str
    diameter_m: float
    velocity_km_s: float
    close_approach_date: str
    distance_km: float
    mass_kg: Optional[float] = None  # opcional, calculado ou fornecido
