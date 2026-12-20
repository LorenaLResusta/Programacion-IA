import csv, time
from collections import Counter
t = time.perf_counter()
with open("datos/viajes.csv", encoding="utf-8") as f:
    horas = Counter(int(fila["inicio"][11:13]) for fila in csv.DictReader(f))
print([horas[h] for h in range(24)])
print(f"{(time.perf_counter() - t) * 1000:.0f} ms")
