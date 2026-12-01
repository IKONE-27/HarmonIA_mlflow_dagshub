from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

EXEMPLE = {"duration_ms": 210000, "popularity": 60, "danceability": 0.7,
           "energy": 0.6, "loudness": -6.0, "mode": 1,
           "instrumentalness": 0.0, "tempo": 120.0, "release_year": 2020}


def test_health():
    assert client.get("/health").status_code == 200


def test_ready():
    assert client.get("/ready").json()["model_loaded"] is True


def test_predict_valide():
    r = client.post("/v1/predict", json=EXEMPLE)
    assert r.status_code == 200
    assert "genre_principal" in r.json()


def test_predict_invalide():
    r = client.post("/v1/predict", json={"tempo": "abc"})
    assert r.status_code == 422


def test_similar():
    r = client.get("/similar", params={"titre": "Future choice whatever", "n": 3})
    assert r.status_code == 200
    assert len(r.json()["chansons_similaires"]) == 3


def test_similar_introuvable():
    assert client.get("/similar", params={"titre": "zzzzzz"}).status_code == 404