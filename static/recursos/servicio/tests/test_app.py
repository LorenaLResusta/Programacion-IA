import pytest
from fastapi.testclient import TestClient

from app.main import app

cliente = TestClient(app)
EJEMPLO = {"hora": 8, "dia": 1, "temp": 15, "lag1": 12, "lag24": 20, "lag168": 22}


def test_salud():
    r = cliente.get("/salud")
    assert r.status_code == 200 and r.json()["estado"] == "ok"


def test_prediccion_conocida():
    r = cliente.post("/prediccion", json=EJEMPLO)
    assert r.status_code == 200
    assert r.json()["viajes"] == pytest.approx(20.8, abs=0.05)


@pytest.mark.parametrize("campo,valor", [("hora", 24), ("dia", 7), ("lag1", -1), ("temp", "calor")])
def test_rechaza_valores_fuera_de_rango(campo, valor):
    r = cliente.post("/prediccion", json={**EJEMPLO, campo: valor})
    assert r.status_code == 422


def test_falta_un_campo():
    datos = dict(EJEMPLO)
    del datos["lag24"]
    assert cliente.post("/prediccion", json=datos).status_code == 422


def test_nunca_negativa():
    r = cliente.post("/prediccion", json={**EJEMPLO, "hora": 3, "lag1": 0, "lag24": 0, "lag168": 0})
    assert r.json()["viajes"] >= 0


def test_pagina_web():
    r = cliente.get("/")
    assert r.status_code == 200 and "Previsión de demanda" in r.text
