"""Se suscribe a las lecturas de los sensores, las valida y las guarda en SQLite.
Avisa cuando una estación se queda sin bicis o sin anclajes.

Uso: python3 recolector.py [--broker localhost] [--puerto 1883] [--bd lecturas.db]
"""
import argparse, json, sqlite3
import paho.mqtt.client as mqtt

CLAVES = {"estacion": int, "ts": str, "bicis": int, "anclajes": int, "bateria_sensor": (int, float)}

ap = argparse.ArgumentParser()
ap.add_argument("--broker", default="localhost")
ap.add_argument("--puerto", type=int, default=1883)
ap.add_argument("--bd", default="lecturas.db")
ap.add_argument("--usuario"); ap.add_argument("--clave"); ap.add_argument("--tls")
ap.add_argument("--max", type=int, default=0, help="parar tras N mensajes (0 = nunca)")
a = ap.parse_args()

bd = sqlite3.connect(a.bd)
bd.execute("""CREATE TABLE IF NOT EXISTS lectura (estacion INTEGER, ts TEXT, bicis INTEGER,
              anclajes INTEGER, bateria REAL, PRIMARY KEY (estacion, ts))""")
cuenta = {"ok": 0, "mal": 0, "avisos": 0}


def valida(o):
    return (isinstance(o, dict) and set(o) == set(CLAVES)
            and all(isinstance(o[k], t) and not isinstance(o[k], bool) for k, t in CLAVES.items())
            and o["bicis"] >= 0 and o["anclajes"] >= 0)


def al_conectar(cli, datos, flags, codigo, props):
    print("conectado:", codigo)
    cli.subscribe("bicituria/estacion/+/ocupacion", qos=1)


def al_recibir(cli, datos, msg):
    try:
        o = json.loads(msg.payload)
    except ValueError:
        o = None
    if not valida(o) or msg.topic.split("/")[2] != str(o["estacion"]):
        cuenta["mal"] += 1
        return
    bd.execute("INSERT OR REPLACE INTO lectura VALUES (?, ?, ?, ?, ?)",
               (o["estacion"], o["ts"], o["bicis"], o["anclajes"], o["bateria_sensor"]))
    cuenta["ok"] += 1
    if o["bicis"] == 0 or o["anclajes"] == 0:
        cuenta["avisos"] += 1
    if cuenta["ok"] % 100 == 0:
        bd.commit()
    if a.max and cuenta["ok"] + cuenta["mal"] >= a.max:
        cli.disconnect()


cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="recolector")
cli.on_connect, cli.on_message = al_conectar, al_recibir
if a.usuario:
    cli.username_pw_set(a.usuario, a.clave)
if a.tls:
    cli.tls_set(ca_certs=a.tls)
cli.connect(a.broker, a.puerto)
try:
    cli.loop_forever()
finally:
    bd.commit()
    print(cuenta)
