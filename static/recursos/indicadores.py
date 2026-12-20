"""Cuadro de mando de la red de estaciones: calcula indicadores a partir de
datos/ocupacion.jsonl y escribe cuadro.html (sin bibliotecas de gráficos).

Uso: python3 indicadores.py
"""
import html
import pandas as pd

o = pd.read_json("datos/ocupacion.jsonl", lines=True)
o["ts"] = pd.to_datetime(o.ts)
est = pd.read_csv("datos/estaciones.csv").set_index("id")
o["vacia"] = o.bicis == 0
o["llena"] = o.anclajes == 0

por_est = o.groupby("estacion").agg(vacia=("vacia", "mean"), llena=("llena", "mean"),
                                    bateria=("bateria_sensor", "last"))
por_est[["vacia", "llena"]] *= 100
por_est["nombre"] = est.nombre
por_est["capacidad"] = est.capacidad
por_hora = o.groupby(o.ts.dt.hour)[["vacia", "llena"]].mean() * 100

# Ritmo de descarga de las baterías de los sensores (puntos por mes) y meses hasta el 50 %
mensual = o.set_index("ts").groupby("estacion").bateria_sensor.resample("ME").min().unstack(0)
ritmo = -mensual.diff().mean().mean()
meses_50 = (por_est.bateria.min() - 50) / ritmo


def barras(serie, color, maximo, etiqueta):
    filas = []
    for i, (k, v) in enumerate(serie.items()):
        w = 300 * v / maximo
        filas.append(f'<text x="0" y="{i * 22 + 15}">{html.escape(str(k))}</text>'
                     f'<rect x="200" y="{i * 22 + 3}" width="{w:.0f}" height="16" fill="{color}"/>'
                     f'<text x="{205 + w:.0f}" y="{i * 22 + 15}">{v:.1f} %</text>')
    return (f'<svg role="img" aria-label="{etiqueta}" width="560" height="{len(serie) * 22 + 6}" '
            f'font-size="13">{"".join(filas)}</svg>')


orden = por_est.sort_values("vacia", ascending=False)
vacias = pd.Series(orden.vacia.values, index=[f"{n} ({c})" for n, c in zip(orden.nombre, orden.capacidad)])
horas = por_hora.vacia.round(1)
pagina = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>Cuadro de mando · BiciTuria</title>
<style>body{{font-family:system-ui,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem}}
.kpi{{display:inline-block;border:1px solid #ccc;border-radius:8px;padding:.6rem 1rem;margin:.3rem}}
.kpi b{{display:block;font-size:1.6rem}}</style></head><body>
<h1>Cuadro de mando de la red</h1>
<div class="kpi">Horas con estación vacía<b>{o.vacia.mean() * 100:.1f} %</b></div>
<div class="kpi">Horas con estación llena<b>{o.llena.mean() * 100:.1f} %</b></div>
<div class="kpi">Hora con más vacías<b>{horas.idxmax()}:00</b></div>
<div class="kpi">Hora con más llenas<b>{por_hora.llena.idxmax()}:00</b></div>
<div class="kpi">Baterías: meses hasta el 50 %<b>{meses_50:.0f}</b></div>
<h2>Porcentaje de horas vacía por estación (capacidad)</h2>
{barras(vacias, "#b45309", 15, "Horas vacía por estación")}
<h2>Porcentaje de estaciones vacías por hora del día</h2>
{barras(horas, "#0e7490", 15, "Vacías por hora")}
</body></html>"""
open("cuadro.html", "w", encoding="utf-8").write(pagina)
print(orden[["nombre", "capacidad", "vacia", "llena", "bateria"]].round(1).to_string())
print(f"descarga media de las baterías: {ritmo:.1f} puntos al mes; 50 % en unos {meses_50:.0f} meses")
