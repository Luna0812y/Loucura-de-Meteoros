from fastapi import FastAPI
from routes import asteroids, simulation

app = FastAPI(title="Meteor Madness API")

app.include_router(asteroids.router)
app.include_router(simulation.router)

@app.get("/")
def home():
    return {"message": "🚀 API do Simulador de Meteoros está rodando!"}
