"""Funciones comunes del módulo Programación de inteligencia artificial.

Lee los datos sintéticos de BiciTuria (carpeta datos/, generada con
`python3 bicituria.py --limpio`) y prepara la tabla de demanda por horas.
"""
import json
import pandas as pd


def demanda(carpeta="datos"):
    """Viajes por hora con el tiempo, la hora, el día y los retardos."""
    t = pd.DataFrame(json.load(open(f"{carpeta}/tiempo.json", encoding="utf-8"))["datos"])
    t["hora"] = pd.to_datetime(t.hora)
    v = pd.read_csv(f"{carpeta}/viajes.csv", parse_dates=["inicio"])
    d = v.set_index("inicio").resample("h").size().rename("viajes").to_frame().join(t.set_index("hora"))
    d["hora"] = d.index.hour
    d["dia"] = d.index.day_of_week          # 0 = lunes
    d["mes"] = d.index.month
    d["lag1"] = d.viajes.shift(1)           # viajes de hace 1 hora
    d["lag24"] = d.viajes.shift(24)         # misma hora de ayer
    d["lag168"] = d.viajes.shift(168)       # misma hora de hace una semana
    return d.dropna()


VARIABLES = ["hora", "dia", "mes", "temp", "lluvia_mm", "viento_kmh", "lag1", "lag24", "lag168"]


def dividir(d):
    """Entrenamiento (enero-septiembre), validación (octubre) y test (noviembre-diciembre)."""
    tr = d[d.index < "2026-10-01"]
    va = d[(d.index >= "2026-10-01") & (d.index < "2026-11-01")]
    te = d[d.index >= "2026-11-01"]
    return tr, va, te
