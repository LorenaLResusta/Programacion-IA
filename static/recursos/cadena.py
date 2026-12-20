"""Cadena de bloques mínima para el registro de mantenimiento de las bicis de BiciTuria.

Cada bloque guarda unas operaciones, la huella (hash SHA-256) del bloque anterior y un
número (nonce) que hace que su propia huella empiece por varios ceros: la prueba de trabajo.
Cambiar un bloque antiguo rompe todas las huellas que vienen detrás.
Uso: python3 cadena.py
"""
import hashlib, json, time

DIFICULTAD = 4          # ceros hexadecimales al principio de la huella


def huella(bloque):
    contenido = {k: bloque[k] for k in ("indice", "anterior", "operaciones", "nonce")}
    return hashlib.sha256(json.dumps(contenido, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def minar(indice, anterior, operaciones, dificultad=DIFICULTAD):
    bloque = {"indice": indice, "anterior": anterior, "operaciones": operaciones, "nonce": 0}
    objetivo = "0" * dificultad
    while not (h := huella(bloque)).startswith(objetivo):
        bloque["nonce"] += 1
    bloque["huella"] = h
    return bloque


def valida(cadena, dificultad=DIFICULTAD):
    """Devuelve el índice del primer bloque incorrecto, o None si toda la cadena es válida."""
    for i, b in enumerate(cadena):
        if b["huella"] != huella(b) or not b["huella"].startswith("0" * dificultad):
            return i
        if i > 0 and b["anterior"] != cadena[i - 1]["huella"]:
            return i
    return None


if __name__ == "__main__":
    cadena = [minar(0, "0" * 64, [{"tipo": "inicio", "texto": "Registro de mantenimiento de BiciTuria"}])]
    lotes = [
        [{"bici": "B0115", "tipo": "cadena", "taller": "T1"}, {"bici": "B0307", "tipo": "sillín", "taller": "T2"}],
        [{"bici": "B0181", "tipo": "frenos", "taller": "T1"}],
        [{"bici": "B0115", "tipo": "rueda", "taller": "T3"}, {"bici": "B0637", "tipo": "luces", "taller": "T2"}],
    ]
    for ops in lotes:
        t = time.perf_counter()
        b = minar(len(cadena), cadena[-1]["huella"], ops)
        cadena.append(b)
        print(f"bloque {b['indice']}: nonce {b['nonce']:>6}  {b['huella'][:16]}…  {time.perf_counter() - t:.2f} s")
    print("¿válida?", valida(cadena) is None)
    cadena[1]["operaciones"][0]["tipo"] = "ninguna"          # alguien intenta borrar una reparación
    print("tras manipular el bloque 1, primer bloque incorrecto:", valida(cadena))
