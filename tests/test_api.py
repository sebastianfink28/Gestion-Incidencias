import os

os.environ["DATABASE_URL"] = "sqlite:///test.db"

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_ciclo_completo():
    r = client.post("/incidencias", json={"titulo": "Impresora", "descripcion": "No imprime"})
    assert r.status_code == 201
    url = f"/incidencias/{r.json()['id']}"
    assert client.patch(url, json={"estado": "resuelta"}).json()["estado"] == "resuelta"
    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_titulo_invalido():
    r = client.post("/incidencias", json={"titulo": "a", "descripcion": ""})
    assert r.status_code == 422
