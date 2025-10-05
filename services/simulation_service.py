# service/simulation_service.py
from datetime import datetime, timedelta
from pathlib import Path
import math
import json

DATA_FILE = Path("data/simulations.json")

V_ESCAPE_TERRA = 11.2  # km/s
JOULES_POR_KILOTON = 4.184e12
UA_EM_KM = 149597870.7

DENSIDADES = {
    'rochoso': 3000,
    'metalico': 8000,
    'misto': 5000,
}

# ----------------------------
# Função para simulação do usuário
# ----------------------------
def user_simulation(input_data: dict):
    diametro = input_data["diametro_m"]
    massa = input_data.get("massa_kg")
    velocidade = input_data["velocidade_km_s"]
    angulo = input_data["angulo"]
    composicao = input_data["composicao"].lower()
    lat = input_data.get("lat", -15.0)
    lon = input_data.get("lon", -47.0)

    # Calcular massa se não fornecida
    if not massa:
        raio = diametro / 2
        densidade = DENSIDADES.get(composicao, 3000)
        volume = (4/3) * math.pi * (raio**3)
        massa = volume * densidade

    # Energia do impacto considerando ângulo
    energia_joules = 0.5 * massa * (velocidade * 1000) ** 2
    energia_joules *= math.sin(math.radians(angulo))
    energia_kt = energia_joules / JOULES_POR_KILOTON

    # Raio da cratera (km)
    raio_cratera = 0.5 * (energia_kt ** (1/3))

    # Trajetória simulada
    trajectory = [{"lat": lat + i*0.01, "lon": lon + i*0.01} for i in range(10)]

    # Datas
    detection_date = datetime.utcnow()
    tempo_s = 24 * 3600  # placeholder
    possible_impact_date = detection_date + timedelta(seconds=tempo_s)

    return {
        "asteroid_name": input_data["asteroid_name"],
        "trajectory_path": trajectory,
        "crater_radius_km": round(raio_cratera, 2),
        "impact_energy_joules": round(energia_joules, 2),
        "impact_energy_kilotons": round(energia_kt, 2),
        "velocity_km_s": velocidade,
        "impact_location": {"latitude": lat, "longitude": lon},
        "detection_date": detection_date.isoformat(),
        "possible_impact_date": possible_impact_date.isoformat(),
        "composicao": composicao,
        "simulacao_usuario": input_data
    }


# ----------------------------
# Classe de cálculo de impacto
# ----------------------------
class CalculadoraImpacto:
    def __init__(self, dados_meteoro: dict):
        self.id = dados_meteoro.get("id")
        self.nome = dados_meteoro.get("name")
        self.composicao = dados_meteoro.get("composicao", "rochoso").lower()
        self.diametro_estimado = dados_meteoro.get("diametro_estimado_m", 50.0)

        close_approach = dados_meteoro.get("close_approach_data", [{}])[0]
        self.velocidade_relativa = float(close_approach.get("relative_velocity_km_s", 20.0))
        self.distancia_minima_km = float(close_approach.get("miss_distance_km", 5000000.0))
        self.data_aproximacao = close_approach.get(
            "close_approach_date_full", datetime.now().isoformat()
        )
        self.is_hazardous = dados_meteoro.get("is_potentially_hazardous", False)

        # Atributos opcionais para sobrescrever valores
        self.angulo = None
        self.massa_kg = None

    # --- Cálculos matemáticos ---
    def _calcular_velocidade_impacto(self):
        return math.sqrt(self.velocidade_relativa**2 + V_ESCAPE_TERRA**2)

    def _calcular_massa(self):
        if self.massa_kg:
            return self.massa_kg
        raio = self.diametro_estimado / 2
        densidade = DENSIDADES.get(self.composicao, 3000)
        volume = (4/3) * math.pi * (raio**3)
        return volume * densidade

    def _calcular_energia_cinetica(self, massa_kg, velocidade_km_s):
        velocidade_m_s = velocidade_km_s * 1000
        return 0.5 * massa_kg * velocidade_m_s**2

    def _calcular_equivalente_tnt(self, energia_joules):
        return energia_joules / JOULES_POR_KILOTON

    def _calcular_raio_destruicao(self, energia_kilotons):
        k = 0.5
        return k * (energia_kilotons ** (1/3))

    def _classificar_perigo(self, energia_kt, distancia_km):
        if energia_kt > 1000 or distancia_km < (0.05 * UA_EM_KM):
            return "critico"
        if energia_kt > 100 and distancia_km < (0.1 * UA_EM_KM):
            return "alto"
        if energia_kt > 10 and distancia_km < (0.5 * UA_EM_KM):
            return "medio"
        return "baixo"

    # --- Executar todos os cálculos ---
    def calcular_todos(self):
        velocidade_impacto = self._calcular_velocidade_impacto()
        massa_kg = self._calcular_massa()
        energia_joules = self._calcular_energia_cinetica(massa_kg, velocidade_impacto)
        energia_kt = self._calcular_equivalente_tnt(energia_joules)
        raio_destruicao = self._calcular_raio_destruicao(energia_kt)
        nivel_perigo = self._classificar_perigo(energia_kt, self.distancia_minima_km)

        # Trajetória simulada
        trajectory = [{"lat": -15.0 + i*0.01, "lon": -47.0 + i*0.01} for i in range(10)]

        return {
            "id": self.id,
            "nome": self.nome,
            "detection_date": self.data_aproximacao,
            "trajectory_path": trajectory,
            "crater_radius_km": round(raio_destruicao, 2),
            "impact_energy_joules": round(energia_joules, 2),
            "impact_energy_kilotons": round(energia_kt, 2),
            "velocity_km_s": round(velocidade_impacto, 2),
            "impact_location": {"latitude": -15.0, "longitude": -47.0},
            "possible_impact_date": (
                datetime.fromisoformat(self.data_aproximacao)
                + timedelta(days=self.distancia_minima_km / velocidade_impacto / 24)
            ).isoformat(),
            "nivel_perigo": nivel_perigo,
            "composicao": self.composicao
        }


# ----------------------------
# Função para salvar simulação
# ----------------------------
def salvar_simulacao_json(simulacao: dict):
    DATA_FILE.parent.mkdir(exist_ok=True, parents=True)
    dados_existentes = []
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as f:
            dados_existentes = json.load(f)
    dados_existentes.append(simulacao)
    with open(DATA_FILE, "w") as f:
        json.dump(dados_existentes, f, indent=4)


# ----------------------------
# Criar simulação (usuário ou API)
# ----------------------------
def criar_simulacao(meteoro: dict, angulo: float = None, velocidade: float = None, massa: float = None, composicao: str = None):
    calculadora = CalculadoraImpacto(dados_meteoro=meteoro)

    # Sobrescrever parâmetros do usuário se fornecidos
    if angulo is not None:
        calculadora.angulo = angulo
    if velocidade is not None:
        calculadora.velocidade_relativa = velocidade
    if massa is not None:
        calculadora.massa_kg = massa
    if composicao is not None:
        calculadora.composicao = composicao.lower()

    resultado = calculadora.calcular_todos()
    resultado["simulacao_usuario"] = {
        "angulo": angulo,
        "velocidade": velocidade,
        "massa": massa,
        "composicao": composicao
    }

    # Salvar simulação em JSON
    salvar_simulacao_json(resultado)
    return resultado
