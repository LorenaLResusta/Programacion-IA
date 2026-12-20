"""Evalúa el modelo en uso: une las previsiones registradas con los viajes reales.

Uso: python3 evaluar_uso.py registros/predicciones.jsonl
"""
import sys
import pandas as pd
from demanda import demanda

MAE_VALIDACION = 2.95          # error medido al entrenar (unidad 1)
ALERTA = 1.25                  # avisar si el error en uso supera en un 25 % al de validación

reg = pd.read_json(sys.argv[1], lines=True).dropna(subset=["momento"])
reg["momento"] = pd.to_datetime(reg.momento)
real = demanda()[["viajes"]]
u = reg.join(real, on="momento", how="inner")
u["error"] = (u.prevision - u.viajes).abs()
semanas = u.set_index("momento").resample("W-SUN").agg(
    previsiones=("error", "size"), mae=("error", "mean"), sesgo=("prevision", "mean"), real=("viajes", "mean"))
semanas["sesgo"] = (semanas.sesgo - semanas.real).round(2)
semanas["alerta"] = semanas.mae > MAE_VALIDACION * ALERTA
print(semanas.round(2).to_string())
print(f"\nMAE en uso: {u.error.mean():.2f} (validación: {MAE_VALIDACION}); latencia media {u.ms.mean():.2f} ms")
