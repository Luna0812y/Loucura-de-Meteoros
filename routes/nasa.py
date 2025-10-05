# routes/nasa.py

from fastapi import APIRouter, Query
from services.nasa_service import get_neo_feed
from models.asteroid import Asteroid

router = APIRouter(prefix="/asteroids", tags=["Asteroids"])

def build_asteroid_list(data):
    results = []
    for date, asteroids in data.get("near_earth_objects", {}).items():
        for asteroid in asteroids:
            # Ignora asteroides sem dados de aproximação
            if not asteroid.get("close_approach_data"):
                continue
            
            # Considera apenas futuras aproximações
            future_approaches = [
                approach for approach in asteroid["close_approach_data"]
                if approach["close_approach_date"] >= "2025-10-05"  # substitua pela data atual
            ]
            if not future_approaches:
                continue
            
            approach_data = future_approaches[0]

            # Propriedades do asteroide
            props = {
                "velocity_km_s": float(approach_data["relative_velocity"]["kilometers_per_second"]),
                "miss_distance_km": float(approach_data["miss_distance"]["kilometers"]),
                "diameter_m": (asteroid["estimated_diameter"]["meters"]["estimated_diameter_min"] +
                               asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"]) / 2,
            }

            results.append({
                "name": asteroid["name"],
                "date": approach_data["close_approach_date"],
                **props
            })
    return results
