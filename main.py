from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def check_health():
    return {"status": "ok"}

@app.get("/players/{player_name}")
def get_player(player_name: str):
    return {"name": player_name, "level": 1}