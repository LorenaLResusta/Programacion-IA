"""Mantenimiento predictivo de las baterías de los sensores de las estaciones.

Ajusta una recta a la batería de cada sensor con los datos de enero a junio, comprueba
la previsión con la batería real del 31 de diciembre y estima cuándo bajará del umbral.
Uso: python3 mantenimiento.py [--umbral 50]
"""
import argparse
import numpy as np
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--umbral", type=float, default=50)
a = ap.parse_args()

o = pd.read_json("datos/ocupacion.jsonl", lines=True)
o["ts"] = pd.to_datetime(o.ts)
o["dias"] = (o.ts - o.ts.min()).dt.total_seconds() / 86400
corte, fin = pd.Timestamp("2026-07-01"), o.ts.max()

filas = []
for est, g in o.groupby("estacion"):
    ent = g[g.ts < corte]
    pendiente, origen = np.polyfit(ent.dias, ent.bateria_sensor, 1)     # puntos por día y valor inicial
    dia_fin = (fin - o.ts.min()).total_seconds() / 86400
    prevista = origen + pendiente * dia_fin
    real = g[g.ts >= fin - pd.Timedelta(days=1)].bateria_sensor.mean()
    dias_umbral = (a.umbral - origen) / pendiente
    filas.append(dict(estacion=est, por_mes=round(-pendiente * 30.4, 2), prevista_31dic=round(prevista, 1),
                      real_31dic=round(real, 1), umbral=(o.ts.min() + pd.Timedelta(days=dias_umbral)).date()))
t = pd.DataFrame(filas).set_index("estacion")
print(t.to_string())
print(f"\nerror medio de la previsión a 6 meses: {(t.prevista_31dic - t.real_31dic).abs().mean():.2f} puntos")
print("primer sensor que llega al umbral:", t.umbral.min(), "· último:", t.umbral.max())
