import sqlite3
from pathlib import Path

DATABASE_PATH = Path("data/players.db")


def create_players_table() -> None:
    DATABASE_PATH.parent.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute(
        "CREATE TABLE IF NOT EXISTS players ("
        "name TEXT PRIMARY KEY, "
        "xp INTEGER NOT NULL DEFAULT 0)"
    )
    connection.commit()
    connection.close()