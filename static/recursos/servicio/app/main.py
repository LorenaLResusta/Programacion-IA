"""Servicio de predicción de la demanda de BiciTuria (FastAPI + ONNX Runtime).

Arranque en local:  uv run uvicorn app.main:app --reload
Documentación interactiva: http://localhost:8000/docs
"""
import json
import logging
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE = Path(__file__).resolve().parent
MODELO = Path(os.environ.get("MODELO", BASE / "demanda.onnx"))
VERSION = os.environ.get("MODELO_VERSION", "1.0")
REGISTRO = Path(os.environ.get("REGISTRO", "registros/predicciones.jsonl"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("prevision")

sesion = ort.InferenceSession(str(MODELO))
ENTRADA = sesion.get_inputs()[0].name


class Consulta(BaseModel):
    """Datos de una hora. Pydantic rechaza con un 422 lo que no cumpla los límites."""
    hora: int = Field(ge=0, le=23, description="Hora del día")
    dia: int = Field(ge=0, le=6, description="Día de la semana, 0 = lunes")
    temp: float = Field(ge=-15, le=50, description="Temperatura en °C")
    lag1: int = Field(ge=0, le=500, description="Viajes de la hora anterior")
    lag24: int = Field(ge=0, le=500, description="Viajes a la misma hora del día anterior")
    lag168: int = Field(ge=0, le=500, description="Viajes a la misma hora de la semana anterior")
    momento: datetime | None = Field(None, description="Hora a la que se refiere la previsión (opcional)")
    model_config = {"json_schema_extra": {"examples": [
        {"hora": 8, "dia": 1, "temp": 15, "lag1": 12, "lag24": 20, "lag168": 22}]}}


class Prevision(BaseModel):
    viajes: float
    modelo: str
    ms: float


app = FastAPI(title="Previsión de demanda de BiciTuria", version=VERSION)


@app.get("/salud")
def salud():
    return {"estado": "ok", "modelo": VERSION}


@app.post("/prediccion", response_model=Prevision)
def prediccion(c: Consulta):
    t = time.perf_counter()
    x = np.array([[c.hora, c.dia, c.temp, c.lag1, c.lag24, c.lag168]], np.float32)
    viajes = max(0.0, float(sesion.run(None, {ENTRADA: x})[0].ravel()[0]))
    ms = (time.perf_counter() - t) * 1000
    registrar(c, viajes, ms)
    return Prevision(viajes=round(viajes, 1), modelo=VERSION, ms=round(ms, 2))


def registrar(c, viajes, ms):
    """Una línea JSON por predicción: lo que entró, lo que salió y cuánto tardó."""
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    fila = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            **c.model_dump(mode="json"), "prevision": round(viajes, 2), "modelo": VERSION, "ms": round(ms, 2)}
    with REGISTRO.open("a", encoding="utf-8") as f:
        f.write(json.dumps(fila) + "\n")
    log.info("prediccion hora=%s viajes=%.1f ms=%.2f", c.hora, viajes, ms)


# La página web se sirve desde el mismo servicio: así no hace falta abrir CORS.
app.mount("/", StaticFiles(directory=BASE.parent / "web", html=True), name="web")
