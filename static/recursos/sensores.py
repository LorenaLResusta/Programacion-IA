"""Simula los sensores de las estaciones: reproduce datos/ocupacion.jsonl publicando cada
lectura por MQTT en bicituria/estacion/<id>/ocupacion.

Uso: python3 sensores.py [--broker localhost] [--puerto 1883] [--horas 48] [--rapidez 0.01]
     (con --usuario y --clave si el broker exige autenticación, y --tls ca.crt para cifrar)
"""
import argparse, json, time
import paho.mqtt.client as mqtt

ap = argparse.ArgumentParser()
ap.add_argument("--broker", default="localhost")
ap.add_argument("--puerto", type=int, default=1883)
ap.add_argument("--horas", type=int, default=48, help="horas de datos que se reproducen")
ap.add_argument("--rapidez", type=float, default=0.01, help="segundos entre horas simuladas")
ap.add_argument("--usuario"); ap.add_argument("--clave"); ap.add_argument("--tls")
a = ap.parse_args()

cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="simulador-sensores")
if a.usuario:
    cli.username_pw_set(a.usuario, a.clave)
if a.tls:
    cli.tls_set(ca_certs=a.tls)
cli.connect(a.broker, a.puerto)
cli.loop_start()

lecturas = {}
for linea in open("datos/ocupacion.jsonl", encoding="utf-8"):
    o = json.loads(linea)
    lecturas.setdefault(o["ts"], []).append(o)

enviadas = 0
for ts in sorted(lecturas)[:a.horas]:
    for o in lecturas[ts]:
        info = cli.publish(f"bicituria/estacion/{o['estacion']}/ocupacion", json.dumps(o), qos=1)
        info.wait_for_publish()
        enviadas += 1
    time.sleep(a.rapidez)
cli.loop_stop(); cli.disconnect()
print(enviadas, "lecturas publicadas")
