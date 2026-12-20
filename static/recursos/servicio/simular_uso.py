"""Simula el uso del servicio: pide la previsión de cada hora de un periodo con datos reales.

Uso: python3 simular_uso.py 2026-11-01 2026-12-31   (con el servicio arrancado)
"""
import json, sys, urllib.request
from demanda import demanda

URL = "http://localhost:8000/prediccion"
desde, hasta = sys.argv[1], sys.argv[2]
d = demanda()
d = d[(d.index >= desde) & (d.index <= hasta + " 23:00")]
for momento, f in d.iterrows():
    cuerpo = {"hora": int(f.hora), "dia": int(f.dia), "temp": float(f.temp), "lag1": int(f.lag1),
              "lag24": int(f.lag24), "lag168": int(f.lag168), "momento": momento.isoformat()}
    pet = urllib.request.Request(URL, json.dumps(cuerpo).encode(), {"Content-Type": "application/json"})
    urllib.request.urlopen(pet, timeout=10).read()
print(len(d), "previsiones pedidas")
