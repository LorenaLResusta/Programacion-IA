"""Clasifica incidencias de BiciTuria con un modelo de lenguaje a través de una API
compatible con OpenAI (Ollama en local, o un proveedor en la nube).

Configuración en el fichero .env (nunca en el código ni en el repositorio):
    IA_URL=http://localhost:11434/v1      # Ollama en local
    IA_MODELO=qwen3:0.6b
    IA_CLAVE=                             # vacía para Ollama; la del proveedor si es en la nube

Uso: python3 cliente_ia.py datos/incidencias.csv 20
"""
import csv, json, os, sys, time, urllib.request, urllib.error

CATEGORIAS = ["anclaje", "rueda", "frenos", "sillín", "luces", "cadena"]
ESQUEMA = {"type": "object", "required": ["categoria", "urgente"],
           "properties": {"categoria": {"enum": CATEGORIAS}, "urgente": {"type": "boolean"}},
           "additionalProperties": False}


def cargar_env(ruta=".env"):
    """Lee KEY=valor de un fichero .env sin bibliotecas externas."""
    if os.path.exists(ruta):
        for linea in open(ruta, encoding="utf-8"):
            linea = linea.strip()
            if linea and not linea.startswith("#") and "=" in linea:
                k, v = linea.split("=", 1)
                os.environ.setdefault(k.strip(), v.split("#")[0].strip())


def preguntar(texto, intentos=3):
    url = os.environ.get("IA_URL", "http://localhost:11434/v1").rstrip("/") + "/chat/completions"
    cuerpo = {
        "model": os.environ.get("IA_MODELO", "qwen3:0.6b"),
        "temperature": 0,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content":
                "Clasificas avisos de averías de bicicletas. Responde SOLO con un objeto JSON "
                f'{{"categoria": una de {CATEGORIAS}, "urgente": true o false}}.'},
            {"role": "user", "content": texto},
        ],
    }
    cabeceras = {"Content-Type": "application/json"}
    if os.environ.get("IA_CLAVE"):
        cabeceras["Authorization"] = "Bearer " + os.environ["IA_CLAVE"]
    peticion = urllib.request.Request(url, json.dumps(cuerpo).encode(), cabeceras)
    for i in range(intentos):
        try:
            with urllib.request.urlopen(peticion, timeout=60) as r:
                return json.load(r)["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and i < intentos - 1:
                time.sleep(2 ** i)            # espera exponencial: 1 s, 2 s, 4 s
                continue
            raise


def validar(respuesta):
    """Comprueba la respuesta del modelo contra el esquema, sin confiar en ella."""
    try:
        d = json.loads(respuesta)
    except json.JSONDecodeError:
        return None
    if not isinstance(d, dict) or set(d) != set(ESQUEMA["required"]):
        return None
    if d["categoria"] not in CATEGORIAS or not isinstance(d["urgente"], bool):
        return None
    return d


def main(ruta, n):
    cargar_env()
    filas = [f for f in csv.DictReader(open(ruta, encoding="utf-8")) if f["categoria"]][:n]
    aciertos = invalidas = 0
    t = time.perf_counter()
    for f in filas:
        d = validar(preguntar(f["texto"]))
        if d is None:
            invalidas += 1
        elif d["categoria"] == f["categoria"]:
            aciertos += 1
        print(f'{f["texto"][:45]:45} real={f["categoria"]:8} modelo={d and d["categoria"]}')
    seg = time.perf_counter() - t
    print(f"\n{aciertos}/{len(filas)} aciertos, {invalidas} respuestas no válidas, "
          f"{seg / len(filas):.2f} s por incidencia")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 20)
