# routes/asteroids.py
from fastapi import APIRouter, Query
from typing import List
from services.nasa_service import get_neo_feed
from models.asteroid import Asteroid
from datetime import date

router = APIRouter(prefix="/asteroids", tags=["Asteroids"])

def build_asteroid_list(data):
    asteroids = []
    for d in data["near_earth_objects"]:
        for asteroid in data["near_earth_objects"][d]:
            if not asteroid.get("close_approach_data"):
                continue
            close_data = asteroid["close_approach_data"][0]
            asteroids.append(
                Asteroid(
                    name=asteroid["name"],
                    diameter_m=asteroid["estimated_diameter"]["meters"]["estimated_diameter_max"],
                    close_approach_date=close_data["close_approach_date"],
                    velocity_km_s=float(close_data["relative_velocity"]["kilometers_per_second"]),
                    distance_km=float(close_data["miss_distance"]["kilometers"]),
                    mass_kg=None
                )
            )
    return asteroids

# -----------------------------
# Listar asteroides em data atual
# -----------------------------
@router.get("/list", response_model=List[Asteroid])
def list_all_asteroids(
    start_date: str = Query(str(date.today())),
    end_date: str = Query(str(date.today()))
):
    data = get_neo_feed(start_date, end_date)
    return build_asteroid_list(data)

# -----------------------------
# Pesquisar asteroides por data
# -----------------------------
@router.get("/search/date", response_model=List[Asteroid])
def search_by_date(
    start_date: str = Query(..., example="2025-10-01"),
    end_date: str = Query(..., example="2025-10-05")
):
    data = get_neo_feed(start_date, end_date)
    results = build_asteroid_list(data)
    return sorted(results, key=lambda x: x.close_approach_date, reverse=True)

# -----------------------------
# Pesquisar asteroides por nome
# -----------------------------
@router.get("/search/name", response_model=List[Asteroid])
def search_by_name(name: str = Query(..., example="2020 QW2")):
    today = str(date.today())
    data = get_neo_feed(today, today)
    results = build_asteroid_list(data)
    return [a for a in results if name.lower() in a.name.lower()]

# -----------------------------
# Pesquisar asteroides por velocidade
# -----------------------------
@router.get("/search/velocity", response_model=List[Asteroid])
def search_by_velocity(
    min_velocity: float = Query(0, example=0),
    max_velocity: float = Query(None, example=50)
):
    today = str(date.today())
    data = get_neo_feed(today, today)
    results = build_asteroid_list(data)
    if max_velocity:
        results = [a for a in results if min_velocity <= a.velocity_km_s <= max_velocity]
    else:
        results = [a for a in results if a.velocity_km_s >= min_velocity]
    return sorted(results, key=lambda x: x.velocity_km_s, reverse=True)
