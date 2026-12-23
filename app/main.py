from fastapi import FastAPI
from app.game_rules import calculate_level

app = FastAPI()


@app.get("/health")
def check_health():
    return {"status": "ok"}


@app.get("/players/{player_name}")
def get_player(player_name: str, player_xp: int):
    return {"name": player_name, "xp": player_xp, "level": calculate_level(player_xp)}
