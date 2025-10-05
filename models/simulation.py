from pydantic import BaseModel
from typing import Dict, List, Optional

# Modelo para simulação real (API)
class SimulationInput(BaseModel):
    asteroid_name: str
    angle_deg: Optional[float] = None
    velocity_km_s: Optional[float] = None
    composition: Optional[str] = None
    mass_kg: Optional[float] = None
    mitigation_strategy: Optional[str] = None

# Modelo para resultado da simulação
class SimulationResult(BaseModel):
    asteroid_name: str
    impact_location: Dict[str, float]
    crater_diameter_km: float
    impact_energy_megatons: float
    affected_area_km2: Optional[float]
    estimated_victims: Optional[int]
    trajectory_path: List[Dict[str, float]]
    mitigation_effect: Optional[str]

# Modelo de entrada do usuário
class UserSimulationInput(BaseModel):
    asteroid_name: str
    diametro_m: float
    angulo: float
    velocidade_km_s: float
    massa_kg: Optional[float] = None   # agora opcional
    composicao: str
    lat: float = -15.0
    lon: float = -47.0


class UserSimulationResult(BaseModel):
    asteroid_name: str
    trajectory_path: List[Dict[str, float]]
    crater_radius_km: float
    impact_energy_joules: float
    impact_energy_kilotons: float
    velocity_km_s: float
    impact_location: Dict[str, float]
    detection_date: str
    possible_impact_date: str
    composicao: str
    simulacao_usuario: Dict
