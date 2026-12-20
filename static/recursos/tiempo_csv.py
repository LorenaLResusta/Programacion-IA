"""Convierte datos/tiempo.json en datos/tiempo.csv para leerlo en KNIME u Orange."""
import csv, json

datos = json.load(open("datos/tiempo.json", encoding="utf-8"))["datos"]
with open("datos/tiempo.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["hora", "temp", "lluvia_mm", "viento_kmh"])
    w.writeheader()
    for fila in datos:
        w.writerow({**fila, "hora": fila["hora"].replace("T", " ") + ":00"})
print(len(datos), "horas escritas en datos/tiempo.csv")
