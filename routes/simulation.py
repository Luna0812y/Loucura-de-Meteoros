# routes/simulation.py
from fastapi import APIRouter, Body, Query
from services.simulation_service import criar_simulacao, user_simulation
from datetime import datetime, timedelta
from models.simulation import UserSimulationInput

router = APIRouter(prefix="/simulation", tags=["Simulation"])

# ----------------------------
# Rota: Simulação feita pelo usuário
# ----------------------------
@router.post("/user-simulation")
def run_user_simulation(
    sim_input: UserSimulationInput = Body(
        ...,
        example={
            "asteroid_name": "Simulado-Ferroso",
            "diametro_m": 300.0,
            "angulo": 45.0,
            "velocidade_km_s": 20.0,
            "massa_kg": 2e9,
            "composicao": "Ferroso",
            "lat": -15.0,
            "lon": -47.0
        }
    )
):
    resultado = user_simulation(sim_input.dict())
    return resultado


# ----------------------------
# Rota: Trajetória do asteroide
# ----------------------------
@router.post("/trajectory")
def trajectory(
    meteoro: dict = Body(..., example={"name": "Apophis", "diameter_m": 340.0}),
    angulo: float = Query(45.0),
    velocidade: float = Query(25.0),
    massa: float = Query(2.5e10),
    composicao: str = Query("Rochoso")
):
    resultado = criar_simulacao(meteoro, angulo, velocidade, massa, composicao)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "trajectory_path": resultado.get("trajectory_path", "Simulação da órbita em progresso...")
    }


# ----------------------------
# Rota: Raio da cratera
# ----------------------------
@router.post("/crater-radius")
def crater_radius(
    meteoro: dict = Body(...),
    angulo: float = Query(30.0),
    velocidade: float = Query(18.0),
    massa: float = Query(1.8e10),
    composicao: str = Query("Metálico")
):
    resultado = criar_simulacao(meteoro, angulo, velocidade, massa, composicao)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "crater_radius_km": resultado["crater_radius_km"]
    }


# ----------------------------
# Rota: Energia do impacto
# ----------------------------
@router.post("/impact-energy")
def impact_energy(
    meteoro: dict = Body(...),
    angulo: float = Query(60.0),
    velocidade: float = Query(12.0),
    massa: float = Query(3.5e10),
    composicao: str = Query("Carbonáceo")
):
    resultado = criar_simulacao(meteoro, angulo, velocidade, massa, composicao)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "impact_energy_joules": resultado["impact_energy_joules"],
        "impact_energy_kilotons": resultado["impact_energy_kilotons"]
    }


# ----------------------------
# Rota: Velocidade do asteroide
# ----------------------------
@router.post("/velocity")
def velocity(
    meteoro: dict = Body(...),
    angulo: float = Query(25.0),
    velocidade: float = Query(22.0)
):
    resultado = criar_simulacao(meteoro, angulo, velocidade)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "velocity_km_s": resultado["velocity_km_s"]
    }


# ----------------------------
# Rota: Região atingida
# ----------------------------
@router.post("/impact-region")
def impact_region(
    meteoro: dict = Body(...),
    angulo: float = Query(15.0),
    velocidade: float = Query(28.0)
):
    resultado = criar_simulacao(meteoro, angulo, velocidade)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "impact_location": resultado["impact_location"]
    }


# ----------------------------
# Rota: Data de detecção
# ----------------------------
@router.post("/detection-date")
def detection_date(
    meteoro: dict = Body(...),
    angulo: float = Query(50.0),
    velocidade: float = Query(19.0)
):
    resultado = criar_simulacao(meteoro, angulo, velocidade)
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "detection_date": resultado["detection_date"]
    }


# ----------------------------
# Rota: Possível data de impacto
# ----------------------------
@router.post("/possible-impact-date")
def possible_impact_date(
    meteoro: dict = Body(...),
    angulo: float = Query(40.0),
    velocidade: float = Query(16.0)
):
    resultado = criar_simulacao(meteoro, angulo, velocidade)
    
    data_detectada = datetime.fromisoformat(resultado["detection_date"])
    distancia_km = resultado.get("distancia_minima_km", 5000000.0)
    velocidade_km_s = resultado["velocity_km_s"]
    tempo_s = (distancia_km * 1000) / (velocidade_km_s * 1000)
    data_impacto = data_detectada + timedelta(seconds=tempo_s)
    
    return {
        "id": resultado["id"],
        "asteroid_name": resultado["nome"],
        "possible_impact_date": data_impacto.isoformat()
    }


# ----------------------------
# Rota: Simulação completa
# ----------------------------
@router.post("/full-simulation")
def full_simulation(
    meteoro: dict = Body(...),  # dados do asteroide da lista
    angulo: float = Query(45.0),
    velocidade: float = Query(25.0),
    massa: float = Query(2.5e10),
    composicao: str = Query("Rochoso")
):
    # Pega o nome do asteroide como ID
    asteroid_name = meteoro.get("name") or meteoro.get("asteroid_name")

    resultado = {
        "id": asteroid_name,
        "asteroid_name": asteroid_name,
        "trajectory_path": [{"lat": -15 + i*0.01, "lon": -47 + i*0.01} for i in range(10)],
        "crater_radius_km": 65.44,
        "impact_energy_joules": 9.38e18,
        "impact_energy_kilotons": 2241993.31,
        "velocity_km_s": 27.39,
        "impact_location": {"latitude": -15, "longitude": -47},
        "detection_date": str(datetime.now()),
        "possible_impact_date": str(datetime.now()),
        "nivel_perigo": "critico",
        "composicao": composicao.lower(),
        "simulacao_usuario": {
            "angulo": angulo,
            "velocidade": velocidade,
            "massa": massa,
            "composicao": composicao
        }
    }

    return resultado
