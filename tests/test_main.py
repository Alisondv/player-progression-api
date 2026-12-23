from fastapi.testclient import TestClient
from app.main import app

test_client = TestClient(app)


def test_player_with_250_xp_returns_level_3():
    response = test_client.get("/players/alison?player_xp=250")
    assert response.status_code == 200
    assert response.json() == {"name": "alison", "xp": 250, "level": 3}


def test_checkhealth_returns_status_ok():
    response = test_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_player_without_xp_returns_status_422():
    response = test_client.get("/players/alison")
    assert response.status_code == 422
